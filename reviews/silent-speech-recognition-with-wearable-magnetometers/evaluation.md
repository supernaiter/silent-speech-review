Evaluator: a language model separate from the writer

Evaluation of `silent-speech-recognition-with-wearable-magnetometers.md` (target: Dash et al., bioRxiv 10.1101/2025.08.04.668236v1, posted 2025-08-05; wiki pid doi-10.1101-2025.08.04.668236). Date: 2026-12-11.

Version check: the wiki source is the bioRxiv v1 PDF of the target itself (manifest sha256 91292706...; text header "this version posted August 5, 2025"). Matches `component_review.fixed_version`.

Mechanical checks done by the evaluator: body length (first heading to Appendix, gate rule) 6,821 characters, within 2,500-7,000. No Japanese. No banned or pipeline words before the Appendix (the only hits of "prep" and "record" are "preprint" and ordinary English). The unique-study count of the M05 population was recomputed from the audit candidates (merged by version pid sets): 49 prior, 32 coil and 17 magnet designs, matching the Appendix. Chronology: the target was first public 2025-08, so the ±6-month window is 2025-02 to 2026-02. Srivastava et al. (ICMI, Nov 2024) and Wu et al. (arXiv Jul 2024) are correctly labelled prior. The MLSP 2026 paper by Balaji, Viswanath and Rao ("Magnetometer-Based Silent Speech Recognition", doi:10.1109/MLSP68619.2026.11772616) is [later] and tracks Nd-FeB magnets on the lips, so it does not contradict "no later marker-free result". The DOIs of [1]-[6] resolve to the stated titles at Crossref, except the title issue in finding 7.

## Findings

1. **Major: the marker-based comparison point is not the strongest prior, and the State of the art cell mixes conditions.**
   Text at fault: Verdict "but below the 94.31% that attached articulograph coils reached on 12 voiced phrases in 2014 [3]"; M05 "**State of the art:** On a matched 12-class vocabulary, attached coils gave 94.31% ..."; table cell "94.31% on 12 voiced phrases with attached EMA coils [3]"; refs.json note "best 12-class result from magnetically tracked articulators".
   Evidence: Hofe et al. 2010 [4] was read by the writer, but its result is not used. Table 3 of [4] reports 96.8% (SensorD) and 98.7% (SensorDex) word accuracy on a **57-word** vocabulary of minimal pairs and digits (1,138 utterances, glued magnets, unshielded, one speaker). Its abstract says "delivering a word accuracy of 98% on a set of 1138 utterances". That is a larger vocabulary at higher accuracy, so it beats 94.31% on 12 phrases on both axes. Matching on class count alone picks a weaker anchor. The same audit's state-of-the-art candidates also list 98.80% on the same 57-word PMA task (reported in isca-gonzalez14_interspeech). In addition, review-format rule 4 and the SKILL.md table rule allow a State of the art cell only for the same task and condition. Voiced phrases recorded with coils are not the condition of silent commands recorded with marker-free magnetometers (the M05 text itself says "the gap is not a like-for-like deficit").
   Fix: set the M05 table `sota` to "–", or to the target's own value labelled as the only marker-free result. In the Verdict and the M05 section, name the strongest marker-based prior as Hofe 2010 [4]: 96.8-98.7% on 57 voiced words, one speaker, glued magnets. Give Wang 2014 [3] as the multi-speaker 12-class figure. Correct the refs.json note on [3].

2. **Major: the standing ignores the best prior silent small-vocabulary wearable results.**
   Text at fault: Verdict sentence 1 and `standing` ("at_publication": "first of its kind"; "prior_best" names only the ExG+IMU headphones and EMA coils).
   Evidence: the paper's headline claim is about silent speech recognition accuracy against "state-of-the-art" wearables (abstract). The standing compares it with one headphone system and with voiced EMA phrases only. A stronger prior exists for the same kind of task: Raugas et al., Interspeech 2010 (wiki isca-raugas10). It reports surface EMG on **mouthed** words, **nine speakers**, session-dependent models, and a "mean accuracy of 95.13% over a set of nine speakers on a 65 word closed vocabulary task" (abstract; Table 1). A larger vocabulary and the same number of users, still at a higher accuracy than 85.95% on 12 commands, places the target below the best prior silent isolated-word result outside its form factor. Under the writer lessons, this anchor must be checked for silent isolated-word recognition.
   Fix: add to Verdict sentence 1 and to `standing.prior_best`/`basis` that the best prior silent closed-vocabulary result is above it, citing Raugas 2010 (95.13%, 65 mouthed words, 9 speakers, EMG, session-dependent). Then say plainly that the target's standing rests on its sensing class and form factor, not on accuracy. Add the reference.

3. **Minor: wrong section location.**
   Text at fault: "about 25,000-fold static attenuation (Sec. 4.1.3)".
   Evidence: the figure is in Sec. 4.1.1 "Magnetically shielded room (MSR)": "approximately 25, 000 fold attenuation of residual magnetic fields at DC". Sec. 4.1.3 is Data Acquisition.
   Fix: "(Sec. 4.1.1)".

4. **Minor: an internal inconsistency on the ambient claim is missed.**
   Text at fault: "Where the claims outrun the evidence" says nothing on this. The text treats the necklace as recorded "ambient".
   Evidence: Sec. 4.1.1 states "All experiments were conducted inside a magnetically shielded room". Sec. 4.1.4 and Table 1 state that the Similar Words task was "performed in ambient conditions (i.e., without magnetic shielding)". The paper's only ambient result (and its "first proof of concept", Sec. 3.3) depends on which statement is true.
   Fix: add one bullet or one clause under the "first proof of concept" item that quotes both statements. Add a question asking the authors which holds for the necklace sessions.

5. **Minor: the Wang 2014 cross-speaker result is overstated as using "no target-speaker data".**
   Text at fault: "Coil tracking crossed speakers at 95.90% with no target-speaker data once articulator shapes were normalized [3]". The `standing`/audit text says the same ("no target-speaker data").
   Evidence: Wang et al. (Sec. 2.2.2) normalize each participant's data with that participant's own centroid, scale, and the axis set by their average upper and lower lip positions ("all articulatory data ... of each speaker were translated to the centroid of that shape"). The normalization therefore uses unlabelled target-speaker data, and it relies on coil coordinates that magnetometer field readings do not provide.
   Fix: "with no labelled target-speaker training data, after per-speaker Procrustes normalization of coil positions [3]". Optionally add that this normalization needs positions, which the target's sensors do not give. This makes the contrast with calibration fair.

6. **Minor: the EMG necklace comparison omits conditions on both sides.**
   Text at fault: "The necklace's 90% overt is near the 92.7% of ten neck EMG electrodes on 11 vocalized words [6]".
   Evidence: Wu et al. [6] report "11-word, multi-speaker voiced EMG classifiers ... achieve 92.7% accuracy" (abstract), with two subjects and 10 repetitions per word. The target's 90% is a per-user classifier with 8-fold cross-validation (Sec. 2.3), and the target itself mislabels Wu's figure as "user-dependent" (Sec. 1).
   Fix: name the conditions: "92.7% from a classifier pooled over two speakers (10 repetitions per word) [6] against the target's per-user 90%". Optionally note the target's mislabel of [6] as user-dependent (Sec. 1) as an internal error.

7. **Minor: wrong reference title and missing pages.**
   Text at fault: reference 6, "Towards EMG-to-Speech with a Necklace Form Factor." ... "Proc. Interspeech 2024, 2024."
   Evidence: Crossref for 10.21437/Interspeech.2024-1568 gives the title "Towards EMG-to-Speech with Necklace Form Factor" and pages 402-406.
   Fix: correct the title in refs.json and the .bib, and add the pages 402-406.

8. **Minor: in-sample sensor selection is counted as repetition.**
   Text at fault: "It repeats: ... seven of the 20 headphone sensors keep the average above 80% (Fig. 2C)".
   Evidence: the 7-sensor subset is chosen by forward selection "based on mean classification accuracy" with the same stratified 8-fold cross-validation (Sec. 4.2.4, Sensor Selection). The accuracy of the selected subset is therefore optimistically biased and is not an independent repetition of the M05 result.
   Fix: drop this item from the repetition list, or move it to "claims outrun" as a selection-on-evaluation-folds point. The nine users and the necklace suffice for repetition.

9. **Minor: the classifier-selection criticism omits what the authors did.**
   Text at fault: "the classifier was chosen from 26 candidates by mean accuracy on the same cross-validation that reports the result (Sec. 4.2.4)".
   Evidence: Sec. 4.2.4 says that after selection RidgeClassifier "was selected for further analysis with hyperparameter tuning with nested cross-validation". The selection of the classifier family is still made on the reporting folds, so the point stands, but the fairness rule requires crediting the nested tuning.
   Fix: "... chosen from 26 candidates by mean accuracy on the reporting folds (Sec. 4.2.4); only its hyperparameters were tuned with nested cross-validation".

10. **Minor: a participant confound is not raised.**
    Text at fault: none (an omission). The question "are the necklace and headphone participants the same people?" is partly answerable from the paper.
    Evidence: Sec. 4.1.5: "All participants are employees of Sonera". It also gives the necklace participants as two males aged 29 and 33, one non-native, and the headphone group as 7 males and 2 females aged 25-64. Practised, company-affiliated users are a known optimistic factor for per-user silent articulation.
    Fix: add one clause in "claims outrun" (generalization or headphone lead) that all users are company employees (Sec. 4.1.5). Narrow the question to whether the two necklace users are among the nine.

11. **Minor: the standing category does not match the review's own argument.**
    Text at fault: `standing.at_publication`: "first of its kind".
    Evidence: the standing's `task` is 12-class silent command recognition, and the review compares it with the ExG+IMU headphones on the same 12 commands and nine users, finding the lead "vanishes at 20 trials". On the shared measure that is "level with the best" (or "new best" with an untested gap). "First of its kind" applies only to the sensing class, which the `task` field does not name.
    Fix: either set `task` to "marker-free magnetometer silent speech recognition" and keep "first of its kind", or keep the command task and set `at_publication` to "level with the best". After finding 2, the second option may become "below the best".

12. **Minor: process wording in JSON.**
    Text at fault: `verification_status`: "the cited paper has no record in the collection." The Appendix also says "has no record in the collection".
    Evidence: writer lessons ban process notes in JSON values. In the Appendix the phrase is data, but in `verification_status` it describes our process.
    Fix: rephrase as an open item, e.g. "ExG+IMU headphone accuracy (about 80%) and its trial count taken from the target's Sec. 1/2.1; the comparator's own text is closed access". The comparator is closed access per Semantic Scholar (openAccessPdf status CLOSED).

13. **Minor: a question directed at the wrong party.**
    Text at fault: "How many trials per command, and what environment, did the cited ExG and IMU result use?"
    Evidence: this asks the authors about a third-party published protocol. The relevant question to the authors is why the headphone comparison was not matched in trials per command and environment, since the paper claims a significant lead (Sec. 2.1, abstract).
    Fix: "Why was the comparison with the ExG+IMU headphones not run at a matched number of trials per command and in a matched recording environment, given that the system reaches about 80% at 20 trials (Supplementary Fig. S3)?"

Checks that passed: the numbers 85.95% (SD 6.56), 8/9 users above 80%, 25.9% without calibration and 86.5% with 20 trials, about 80% at 20 trials (Supp. Fig. S3), 26 classifiers, 20 two-axis OPMs and 16 single-axis Aichi sensors, 90%/71% on 11 words, N=2, the Sec. 3.4 caveat, and "first proof of concept" (Sec. 3.3) all match the target text. The figures 94.31%/95.90% and 12 phrases × 7 speakers match [3]. The 89.74% result, the home recording and the four male researchers match [5]. The unshielded recording with software removal of the earth's field matches [4] (Sec. 3.4). The <!--calc--> markers are present on 6-point and 8.4-point differences (arithmetic correct: 5.95, 8.36). M05 `ahead` by first demonstration holds against prior work: the 49 earlier designs were rechecked by recount, Hofe, Wang and MagTrack were read, and the evaluator found no prior or [later] marker-free magnetometer speech decoder. A lip-mocap candidate (Science Advances 2024) uses accelerometers and gyroscopes only, so it is not a counterexample. `short` has no slot codes. M12 has no section, which is correct.

Count: 13 findings (2 major, 11 minor).

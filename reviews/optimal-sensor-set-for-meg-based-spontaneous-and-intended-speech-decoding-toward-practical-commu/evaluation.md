Evaluator: a language model separate from the writer

# Evaluation: optimal-sensor-set-for-meg-based-spontaneous-and-intended-speech-decoding-toward-practical-commu

Sources checked: target PDF text (fnhum-1925703-meg-sensor-set/source/sc_text.txt, Secs. 2.1-5, Algorithm 1) and its figure pages 7 and 11 (Figs. 3, 4, 8, 9) rendered from sc.pdf; PMC text of the same article (pmc-13642280-megsens, same DOI, version of record, so the version is right); Dash et al. 2024 (pmc-12379578-spont-intend: Method, Results, Discussion, Fig. 1A table, reference list); Dash et al. 2020 IEEE Access (pmc-7668411-megsel, Sec. IV-B); Suppes et al. 1997 (pmc-25146-brainwave, EMG passage); Csaky et al. 2025 (channel passage); the two audits, slots.json, verdict.json, the row JSON and linkedin.txt. DOIs checked against Crossref and arXiv 2505.15355 against arXiv. check_review.py: 0 FAIL, 1 WARN (9 papers read besides the target), body 6,935 characters.

## What holds

- Standing comparison with Dash et al. 2024 is the right anchor. Same seven speakers ("The whole dataset collected in Dash et al. (2024) was reused", Sec. 2.1), same segment definition (intended = same-length window before acoustic onset, in both papers), same split rule (first 70% train, last 30% test, in both papers). 67.19% (1D CNN, intended) and 90.40%/79.02% (overt) match the 2024 text. No other result on this dataset exists in the collection (the only other works citing Dash 2024 are a 2026 systematic review). Prior/concurrent labels are right: every reference first appeared before 2026-03 (Csaky 2025-10, de Zuazo 2025-05, Orpella 2022-05).
- Arithmetic marked as own calculation checks out: 2.3-5.3 and 19.4-24.7 points; 0.52/0.37 = 1.41; about 37 inner trials (1,242/7 x 0.7 x 0.3); the "up to about 20 points" bound is reasonable (the maximum of 203 chance-level accuracies on 37 trials averages about 72%, by simulation).
- M05 `standard` follows the rule: the design is the group's own 2020 wrapper (Sec. 2.6.1 "adapted from Dash et al. (2020c)"), read and cited. The 2020 numbers (9 of 196, 54.34% vs 45.46%, five classes, selection on CV accuracy) match Sec. IV-B and Sec. III-D of that paper.
- The M12 section is justified under the M12 rule: it names the conclusions it undoes ("7-8 sensors beat 203"; "intended speech").
- Quotes checked against the target are exact (Sec. 4 "classifiers are too simple...", "rather than exact locations to place sensors", "These performance levels (accuracies) are convincing and can be generalized", "pending replication in a larger cohort"; Sec. 3.3 F(6,36) = 3.83, p = 0.0047, and the post-hoc sentence that names Upper High-Gamma on both sides). The 250 Hz and 24-sensor points are fair.
- Citations: all nine DOIs match their titles, venues and years; arXiv 2505.15355 is de Zuazo et al., 2025. The Orpella bioRxiv title is the v1 title (Crossref now shows the retitled later version, "Decoding imagined speech reveals speech planning and production mechanisms"); acceptable because v1 is the version read.

## Findings

1. **Major. The central claim fixes one reading of an internally inconsistent method and leaves out the paper's own held-out subset evidence.**
   Text at fault: "so no subset is scored on the last 30% (Sec. 3.1)" (M12 section); `short`: "never scored on held-out trials"; standing `basis`: "the subset figures are not scored on the held-out block"; linkedin.txt: "never scored on the held-out block".
   Evidence: (a) The paper contradicts itself on where selection is scored. Sec. 2.6.1 says the algorithm runs "using only the training set", but Algorithm 1, line 4 reads "Evaluate acc(c) using S ∪ {c} on a 70/30 split", Sec. 3.1.1 calls 85.8% a "mean hold-out decoding accuracy", and the Fig. 1E caption places selection on the outer split ("evaluate accuracy using a 70/30 chronological train/test split across three decoding analyses, including optimal sensor selection"). The mismatch between the curve's all-sensor reference lines (62.1/62.5/64.4/68.3%) and the Fig. 3 test-block baselines (61.9/64.9/65.7/71.0%) makes an inner split the more likely reading (the RBF SVM is deterministic, so a different value means a different evaluation set), but the paper never says so. Under either reading the review's substance holds: S* = S[1 : arg max(a)] (Algorithm 1, line 10), so 85.8-91.4% is the maximum of the selection criterion itself and is optimistically biased. If the inner reading is right, the subset is never scored on the last 30%. If the outer reading is right, it is scored there, but that block chose the sensors. "Never scored on the held-out block" is true only under the first reading. (b) The paper does score each S* on the 70/30 split, one band at a time (Sec. 2.6.3 repeats the Sec. 2.6.2 analysis, which is "trained and evaluated on the same chronological 70/30 hold-out split"). In Fig. 9 those accuracies sit at about 55-66%, at the level of the all-sensor single-band values in Fig. 8, and the authors write that they "were overall lower than those using all bands (Figure 4 ...)" (Sec. 3.3). This is the only subset evidence on held-out trials in the paper, and it points against "7-8 sensors beat 203". The review does not use it, although notes entry t44 records it.
   Fix: In the M12 section, replace the clause with: "S* is the arg max of the selection curve (Algorithm 1, line 10), so 85.8-91.4% is the peak of the selection criterion, not an independent test score. The text places selection inside the training set (Sec. 2.6.1), while Fig. 1E and Algorithm 1 place it on the 70/30 split. The curves' all-sensor lines (62.1-68.3%) differ from the test-block baselines of Fig. 3 (61.9-71.0%). Where the subsets are scored on the 70/30 split, band by band (Sec. 2.6.3, Fig. 9), they reach about 55-66%, which the authors call 'overall lower' (Sec. 3.3)." Reword `short` to "...is the peak of the selection curve, with no independent held-out score..." and the standing basis and linkedin.txt to match. Add a question: "Sec. 2.6.1 says selection used only the training set; Fig. 1E and Algorithm 1 place it on the 70/30 split. Which one is right?"

2. **Minor. The 300 ms evidence is attributed to the wrong source.**
   Text at fault: "on these recordings the 2024 authors cite articulation artifacts at least 300 ms before onset [[2]]".
   Evidence: Dash et al. 2024, Discussion: "A previous EEG study (Ouyang et al., 2016) noted the presence of articulation artifacts at least 300 ms before voice/acoustic onset. Consequently, it is possible that these motor-related artifacts preceding the acoustic onset might have influenced the decoding performance in our study." The 300 ms comes from an EEG study, not from these recordings. It is a limitation the same group stated about this dataset.
   Fix: "the 2024 study on these recordings names, as its own limitation, articulation artifacts reported by an EEG study at least 300 ms before onset [2], which a 0.37-0.52 s window covers<!--calc-->."

3. **Minor. A same-group prior with movement tracking is left unclassified, although a paper the review read describes it.**
   Text at fault: Appendix, "4 further MEG decoders the target cites have no source text and stay unclassified (Dash et al. 2018 GlobalSIP, ...)"; M12 "16 of 19 ... three do".
   Evidence: Dash 2024, Discussion: "in a previous study that incorporated movement tracking, we showed that overt speech decoding from MEG signals is clearly a combination of both neural and movement signals (Dash, Ferrari, Malik, & Wang, 2018)". The reference list identifies this as the GlobalSIP 2018 paper. The rules ask for the authors' own earlier papers to be counted as priors, and for cited priors to be labelled through the citation.
   Fix: Classify GlobalSIP 2018 as an explicit movement analysis (labelled as taken from the 2024 study's description). Report 4 of 20, or keep 3 of 19 and add one sentence: the group's own 2018 study found overt MEG decoding mixes neural and movement signals [2], which makes the missing control on the pre-onset window more serious.

4. **Minor. The Verdict gives the wrong grounds for M12 `behind`.**
   Text at fault: "Evaluation (M12) is behind the best comparable work: the 7-8-sensor gain is scored on the split that chose the sensors, against baselines weaker than the same group's 79.02% overt LDA..."
   Evidence: The `behind` rule needs at least 3 earlier works meeting a condition the target misses. The review has that only for the movement test (Suppes 1997, Orpella 2022, Anastasopoulou 2024; the best one, Orpella, was read). For subset scoring, the review itself says no earlier MEG decoder scored a subset on held-out trials (M05 State of the art), so that half cannot support `behind`. The M12 section ends correctly ("the closest being EMG-checked imagery decoding [5]"), but the Verdict justifies `behind` with the selection and baseline points and does not say how the rule is met.
   Fix: "Evaluation (M12) is behind the best comparable work on movement control: three of 19 earlier MEG decoders test for it [4][5][6], the closest being EMG-checked imagery decoding [5]. Separately, the subset gain is the peak of its own selection curve, and the full-array baselines are weaker than the same group's 79.02% overt LDA [2]."

5. **Minor. "Below the best" is stated without its condition.**
   Text at fault: Verdict sentence 1 "reach 61.9% (SVM) and 64.9% (random forest) ... below the 67.19%"; standing `at_publication: "below the best"`.
   Evidence: The random-forest gap is 2.3 points over seven participants with a between-participant SD of 13.0% (Sec. 3), and no test is run. The trial sets differ slightly: 1,242 trials here (Sec. 3) against 600 yes + 648 no = 1,248 in the 2024 table (Fig. 1A)<!--calc-->. Preprocessing also differs: the 2024 study marked muscle artifacts and ran ICA; Sec. 2.3 here describes neither. "Same split" is the same split rule, not the same test trials. The direction is right; the gap is within spread.
   Fix: Keep "below the best", but add "by 2.3-5.3 points, within the spread across participants, and with different preprocessing (ICA in 2024)". Change "same ... split" to "same 70/30 chronological split rule".

6. **Minor. The M05 state-of-the-art cell uses a different task.**
   Text at fault: M05 table cell "9 of 196 gradiometers, 54.34% vs 45.46%, five imagined phrases, selection-scored [[3]]".
   Evidence: Check 4 and SKILL.md allow a state-of-the-art cell only for the same task and condition. Ref. 3 is cued five-class imagined phrases with 20% chance, not uncued binary yes/no. The prose can keep it as the closest design.
   Fix: Set the M05 `sota` to "–" in slots.json and re-render.

7. **Minor. The duration point is overstated.**
   Text at fault: "window length equals word duration (Sec. 2.4), so length carries the class."
   Evidence: Band power is "the mean squared amplitude of each reconstructed component" (Sec. 2.5), so it is normalised for length. Length can still leak through the low DWT levels on 0.37 s windows, but "carries" states as fact what is a risk. The authors' own equivalence test (Sec. 3, "effect size = 0.16") should be credited before it is criticised; a 0.15 s difference in means sits oddly with that effect size.
   Fix: "...so length can carry the class; no length-matched control is reported, and the reported equivalence effect size (0.16) is hard to square with means of 0.37 and 0.52 s<!--calc-->."

8. **Minor. Process notes in the JSON.**
   Text at fault: <slug>.json `verification_status.open_items`: "the named deciding priors were read at the cited passages", "Figure-only values (Figs. 4-9) taken from the text of Secs. 3.1-3.3."
   Evidence: writer_lessons ban process notes in JSON fields.
   Fix: Remove these two items. Keep the substantive item about the split, reworded as a finding about the paper.

9. **Minor. Reading budget exceeded.**
   Text at fault: check_review WARN "9 papers read in full besides the target (budget 8)".
   Evidence: Both topics are new, so the exception for reused tables does not apply. The reads were Dash 2020a/2020c/2024, Suppes, Voigtlaender, Csaky, Orpella, Anastasopoulou and de Zuazo.
   Fix: Move one of the M05 whole-array examples (e.g. Csaky [9]) to a matching-passage label rather than a read, or accept the WARN and justify it in the Appendix.

## Published review of Dash et al. 2020 (read only, origin/main e3eab96)

`reviews/meg-sensor-selection-for-neural-speech-decoding/review.md` is wrong where it describes how this paper scored 85.8%. The exact sentence (M05 State of the art, line 15):

> "A [later] 2026 study by the same senior author runs SVM forward selection on the training set and keeps 7.4 ± 4.6 of 203 gradiometers, 85.8% against 62.1% with all on a chronological 30% test block (yes/no, binary, seven participants) [[6]](#ref-6)."

The M12 section repeats it (line 23): "The 2026 MEG study [later] selects on the training set only and tests on a later chronological block, which its authors say avoids leakage [[6]](#ref-6): 85.8% binary, seven participants." The M12 table cell says "Selection on training set, chronological test block".

Why it is wrong: 85.8% and 62.1% are the peak and the all-sensor reference line of the selection curve (Sec. 3.1.1, Fig. 4; S* = S[1 : arg max(a)], Algorithm 1). They are not a score of a training-selected subset on the chronological 30% block. The test-block all-sensor SVM baseline is 61.9% (Sec. 3, Fig. 3), not 62.1%. If selection ran inside the training set (Sec. 2.6.1), 85.8% is an inner validation peak and no test-block score exists. If it ran on the outer split (Algorithm 1, line 4; Fig. 1E), the test block chose the sensors. In neither case is the 2026 paper a model of selection separated from testing, so it should not be the M12 state of the art for that property. The "avoids data leakage" wording the published review credits belongs to the paper's general description of the chronological split (Sec. 2.6), not to the subset figures. This is a correction for whoever owns the published review; this evaluation does not change it.

Count: 9 findings (1 major, 8 minor), plus 1 error in the published Dash 2020 review.

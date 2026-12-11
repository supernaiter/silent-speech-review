Evaluator: a language model separate from the writer

# Evaluation: Silent Speech Eyewear Interface (Sensors 2024, doi:10.3390/s24227368)

Sources checked: target JATS text (wiki `doi-10.3390-s24227368/source/sc_text.txt`, VoR, PMC11598394; received 2024-09-14, published 2024-11-19), E-MASK text (wiki `doi-10.1145-3519391.3519399/source/sc_text.txt`), the M05/M12 audit files, notes.json, Crossref for all eight DOIs, wiki registrations for sEMG silent-word recognizers.

Confirmed correct: all target numbers quoted (0.76/0.70/0.58/0.46, Table 5 values 0.76/0.63/0.48/0.73/0.61, Table 2 F 0.78/0.86/0.87/0.90 and min-row 0.70 for three points vs prose 0.78), the 21-command list identity between target Table 3 and E-MASK Table 2, E-MASK 84.4%/79.1% (Sec. 6.2), the "first study" sentence (Sec. 1 and Abstract), the absence of EchoSpeech/MuteIt from the target's references, all calc arithmetic (8.4 points, 31%, 17%, 37%, 6%, 9 per class), the M12 design counts (walking 5, re-attachment 3, neither 11 of 18), and all DOIs, titles, venues, years and pages.

## Findings

1. **Major — M12 comparison with E-MASK is not matched (participants and training condition).**
   Text: Verdict "on both tests the paper trails E-MASK on the same commands: 0.63 against 77.6% after re-attachment, 0.61 against 79.1% walking"; M12 "E-MASK (2022) reports 79.1% walking and about 77.6% across a re-attachment"; slots.json M12 sota "77.6% across a re-attachment".
   Evidence: E-MASK Sec. 7.2 says the session test used "two sessions of data ... in preliminary study", and Sec. 5.1 says "In this preliminary study, there was only one participant." So 77.6% is one participant (20 repetitions, sitting), against the target's five-participant mean of 0.63. The review never says this. E-MASK Sec. 7.2 is also worded inconsistently ("approximately 15% lower than that of the session-independent accuracy" and "session-independence was only approximately 6.8% lower than ... sitting"). 84.4 − 6.8 = 77.6, so the 77.6% is most likely the cross-session figure, but the paper's own wording is ambiguous.
   Fix: state "one participant, preliminary study" wherever 77.6% appears (Verdict, M12 SOTA line, table cell, standing). Either drop it from the Verdict's "trails E-MASK on both tests" or qualify it. Note the ambiguous wording in the M12 section or the claims section.

2. **Major — the walking-loss comparison mixes training protocols.**
   Text: M12 "relative losses of 17% and 37%<!--calc-->, against a 6% relative loss from sitting to walking for E-MASK".
   Evidence: E-MASK collected separate sitting and walking datasets (Sec. 6.1) and reports one accuracy per condition (Sec. 6.2). Nothing says its walking model was trained on sitting data. The like-for-like target figure is within-condition: 0.76 → 0.61 (Table 5B), a 20% relative loss <!--calc-->, not the 37% loss under stationary training. The Verdict already pairs E-MASK 79.1% with the target's within-condition 0.61, which is inconsistent with the 37%-vs-6% sentence.
   Fix: compare 0.76→0.61 (20% relative) with E-MASK's 84.4→79.1 (6%). If the 37% figure is kept, present it separately as the cost of not retraining, and say E-MASK reports no such condition.

3. **Major — the M05 population misses earlier sEMG silent-word recognizers, which overturns the "usual approach".**
   Text: "Among 18 earlier worn silent command recognizers, the most common sensor is a strain or pressure sensor on the skin, throat or mask (6 of 18), followed by surface EMG (4)…"; table "Strain or pressure sensors on the skin, throat or mask (6)"; slots.json M05 matched 6, n 18.
   Evidence: the inclusion rule admits non-camera silent word recognizers on the face or neck with skin-attached sensors and sets no lower year bound. The wiki holds prior sEMG silent word recognizers that fit this rule and do not appear among the 160 candidates at all: `isca-raugas10-subvocal` / `isca-raugas10_interspeech` (Raugas 2010, 95.13% on 65 mouthed words, EMG; the writer lessons require it to be checked), `isca-meltzner08-subvocal` (Meltzner 2008, sEMG on neck and face, subvocal words), `doi-10.1088-1741-2552-abca14` (HD-sEMG silent speech recognition, 2021) and `oa-W2992647453` (AlterEgo continuous silent speech recognition, 2019, a head-worn sEMG device). With these, surface EMG has at least 8 prior designs against 6 for strain. The usual design changes and the denominator rises above 18. The candidate search was keyed to eyewear/earable/headset terms, so face- and neck-electrode work was missed.
   Fix: add the missing sEMG recognizers (and check `isca-janke10-emgfeedback` and `isca-wand11_interspeech` against the word/command boundary). Recount, and change the usual approach to surface EMG (or justify a narrower boundary, e.g. "integrated into a worn accessory", applied consistently, since tattoo/graphene/strain-gauge patches are now included). Update the slots.json matched/n and the Appendix denominators. The same population feeds M12, so recount its "neither test" figure too.

4. **Major — standing: "only earlier result on the identical command list" overstates the uniqueness and leaves out a superset prior.**
   Text: Verdict "was below the only earlier result on the identical command list, 84.4% … still the only other result on that list (Appendix)"; Appendix "the 21-command list occurs only in E-MASK and the target".
   Evidence: the target says its 21 commands "were selected from previous research [2]", i.e. Derma (Sec. 7.1). E-MASK says its command content is "the same previous study [26]", also Derma. Derma recognized 35 silent commands at 94% (notes.json, abstract). The 21-command list is therefore a subset of a list on which a worn sensor had already reached 94% in 2021. E-MASK also reports 92.6% for silent speech on the same 21 commands in its one-participant preliminary study (Sec. 5.2).
   Fix: in the standing, name Derma's 35-command superset (94%, 2021) as the larger-vocabulary prior from which the list was taken. Keep 84.4% as the matched multi-participant anchor and note E-MASK's 92.6% (one participant). Rephrase the Appendix command-list sentence ("the 21-command list is drawn from Derma's command set; as a 21-command set it occurs only in E-MASK and the target").

5. **Minor — an authors' caveat is presented as the review's finding.**
   Text: claims section "It shows that recalibrating after every donning works, not tolerance to re-attachment".
   Evidence: Sec. 9.2: "This paper did not investigate the scenario of mounting position misalignment, making this verification a subject for future research". The conclusion says "We have also found that accuracy is reduced by device misalignment". The authors also recommend "recollecting the gesture training data" (Sec. 9.2).
   Fix: credit Sec. 9.2. The review's own point is the narrower one: the 0.73 is within-recording CV, and the claim "can be used with high accuracy if the training data is re-collected at the time of re-attachment" (Sec. 8.3) is phrased as robustness.

6. **Minor — wrong attribution of the "effort" statement.**
   Text: M12 "The authors attribute the loss to a shifted measurement point and state the effort of re-collecting data (Sec. 8.3)."
   Evidence: the effort sentence in Sec. 8.3 concerns walking training data ("obtaining training data in the walking condition requires a little effort"). For re-attachment, Sec. 9.2 says the "user's burden is minimal".
   Fix: "…and note that collecting walking-condition training data takes effort (Sec. 8.3), while calling re-collection at re-attachment a minimal burden (Sec. 9.2)."

7. **Minor — the body exceeds the length limit.**
   Text: from "## Verdict" to before "## Appendix".
   Evidence: 7,169 characters without the calc markers (7,224 with them), above the 7,000 cap.
   Fix: trim about 200 characters, e.g. the second sentence of the M05 SOTA line or the "joins five other skin-motion principles" clause.

8. **Minor — M06 is listed as changed but has no section, and its note contains an unstated inference.**
   Text: plan.json `changed: [M05, M06, M12]`; no `### M06` section; slots.json M06 note "LSTM 0.76 vs DTW 0.70 on the same folds (Table 4)".
   Evidence: Sec. 7.2 says both methods used 10-fold CV but does not say the folds were the same.
   Fix: either move M06 to incidental (it is one clause in the Verdict) or add a short section. Change the note to "under the same 10-fold protocol".

9. **Minor — process wording in the Appendix.**
   Text: "60 further matches from a second keyword search"; "5 of the 18 counted by their abstracts".
   Evidence: these describe the search mechanics, not the data, which the rules forbid in published text.
   Fix: "136 keyword matches in the main text across two keyword sets"; drop or rephrase "counted by their abstracts" as "5 of the 18 classified from abstracts only" (avoid "classified from"): e.g. "5 of the 18 known only from their abstracts".

10. **Minor — metric mix in the M05 state-of-the-art line.**
    Text: "At larger vocabularies, glasses-mounted acoustic sensing (2023) reaches 4.5% WER on 31 commands [6]".
    Evidence: EchoSpeech's 4.5% is a WER on continuous command recognition, set beside accuracy figures in the same paragraph. The rules forbid cross-metric comparison without stated conditions.
    Fix: add EchoSpeech's conditions from its paper (WER, number of participants, user dependence, continuous commands) or move the figure to the first-claim discussion only.

Count: 10 findings (4 major, 6 minor).

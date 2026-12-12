Evaluator: a language model separate from the writer

# Evaluation: brain-machine-interfaces-for-real-time-speech-synthesis (pmc-3637898-guenther)

Source check: papers/pmc-3637898-guenther/source/text.txt is the NIH author manuscript (NIHMS461122) of the EMBC 2011 paper, DOI 10.1109/IEMBS.2011.6091326, pp. 5360-5363; it is the target itself. The wiki registration labels the venue "PLoS ONE" and has no DOI; the review correctly uses EMBC 2011.

Points checked and found correct:
- Distinct from the 2009 PLoS ONE implant study: §II re-reports that study (56 clusters, r=0.49/0.57, under 50 ms, 25 sessions, block t-test of zero slope all appear in PMC2784218), §III is a new EEG pilot (48-channel EEG, one subject, one 1-hour session, 60 training trials, 90 online trials). The review's "the intracortical half of the paper re-reports [2] and adds no new data" holds.
- 0.71 over 90 trials on three vowel targets (AA, IY, UW), 0.75 audio-visual vs 0.63 audio-only, "not significantly different", no test named, no chance level: all match §III. The calc 45/60 and 19/30 (64/90 = 0.71) is consistent and marked.
- Limb imagery mapped to vowels: §III states "left hand movement for UW, right hand movement for AA and foot pressing for IY. Limb imagery was used for reliability and known EEG response; future work will involve speech imagery." The claim is in the source; "relabelled" is the review's wording of that mapping and is fair.
- 2009 implant figures "45% first block to 70% last block" match PMC2784218 ("rose from 45% on the first block to 70% on the last block across sessions").
- M06 "ahead, first demonstration": no counterexample found. Pre-2012 wiki papers with EEG/MEG/NIRS plus synthesis plus real-time/feedback terms resolve to the target, the 2009 implant study, and the group's 2010 reviews (Brumberg et al. 2010 Speech Communication; Brumberg & Guenther 2010 Expert Rev Med Devices), which describe only offline EEG vowel-imagery discrimination (e.g. DaSalla 2009) and the implant loop. The 2018 study's own background ([22] implant, [23] Hands et al. 2014 sEMG, [24]-[26] EEG cursor/auditory BCIs without speech synthesis) names no earlier EEG synthesis loop. Earlier auditory-feedback BCIs (Nijboer 2008, Hinterberger 2004) sonify SMR/SCP but do not synthesize speech. The verdict holds as a first demonstration, with one participant and 90 trials over three runs as the stated repetition.
- 2018 speech-imagery future work: supported ("on using speech-motor imagery (of the jaw, lips, and tongue), rather than limb-motor imagery, to control the speech synthesizer", Discussion).
- 2018 numbers 68.3% AV, 50.1% AO, 47.2% VO, four-alternative task with 25% chance, three sessions, limb mapping (left hand UW, right hand AA, bilateral feet IY), 16 analysed of 18 recruited: all correct.
- DOIs checked for refs 1, 4, 6, 7, 8, 10, 11, 12: titles, pages and years match. Ref 9 (Communications Biology 4, 1055) is the known article.
- Body length in range (gate reports 6,800 characters); no banned wording found in the body, JSON or Appendix.

## Findings

1. **Major. The 2018 comparison credits the 68.3% to all 16 participants and calls it a replication "at a similar level".**
   Text at fault (Verdict and verdict.json "position"): "today the best non-invasive figure is the group's [later] 16-participant study at 68.3% with audio-visual feedback"; "but the [later] study reproduced it at a similar level in 16 people"; verdict.json standing.today: "68.3% audio-visual, 50.1% audio-only, four-outcome task with 25% chance, 16 analysed participants"; M06 body: "shows the capability holds across people".
   Evidence: the 2018 study is between-subjects. The 16 analysed participants were split into AO, VO and AV groups, and 68.3% is the mean of the AV group, which had five participants ("all five AV participants", Discussion). The audio-only group averaged 50.1% and the visual-only group 47.2%. The task also differs: a 6 s response period, a four-alternative scoring rule (an LDA vowel classifier, with AE to avoid) instead of the 1.5 bark circle, and training over three sessions. So 68.3% is not a 16-person level, and 50.1%/47.2% are not "similar" to 0.71 under any like-for-like reading. The review elsewhere warns against cross-protocol comparisons but makes one here.
   Fix: "the group's [later] study (16 analysed participants in three feedback groups, three sessions) reached 68.3% in its five-person audio-visual group, 50.1% audio-only and 47.2% visual-only, on a four-alternative task with 25% chance [3]". Replace "reproduced it at a similar level in 16 people" with "showed that EEG control of the synthesizer recurs across 16 people, under a different scoring rule [3]". Make the same change in verdict.json standing.today and in the M06 sentence about the capability holding across people.

2. **Minor. "Contradicted" overstates the 2018 result's bearing on the pilot's feedback inference.**
   Text at fault: "the inference that the user 'did not heavily rely on visual information' ... was contradicted by the group's [later] study"; "The group's [later] study reports the opposite".
   Evidence: the pilot is a within-subject null (one user, 60 vs 30 trials). The 2018 result is a between-group difference among different, naive users on a different task. The 2018 authors describe their results as "consistent with prior results" of the implant study. A group-level difference in other people does not contradict one user's non-significant comparison; the real weakness is that the pilot cannot support the inference at all, which the review already states.
   Fix: "was not borne out at group level by the group's [later] between-subjects study, where audio-visual feedback beat audio-only, 68.3% against 50.1% [3]", and in the bullet, "reports a group-level advantage for audio-visual feedback".

3. **Minor. The M06 state-of-the-art cell cites a result under a different scoring rule without saying so.**
   Text at fault: table M06 "[[3]](#ref-3) (2018): 68.3%, four-outcome task"; slots.json M06 sota.
   Evidence: rule 4 allows a state-of-the-art cell only for the same task and condition. The 2018 four-alternative classifier scoring is not the target's 1.5 bark endpoint rule, and 68.3% is one five-person feedback group.
   Fix: either "–", or keep it with the deciding conditions: "[3] (2018): 68.3%, AV group (n=5), four-alternative, 25% chance; different scoring".

4. **Minor. The scope of "none used scalp EEG" is ambiguous.**
   Text at fault (Verdict): "of 101 candidate studies on real-time or causal synthesis, the one earlier loop was intracortical and none used scalp EEG (Appendix)".
   Evidence: one of the 101 candidates, [3], does use scalp EEG. The sentence means "none earlier", but it reads as covering all 101.
   Fix: "of 101 candidate studies, the one earlier loop was intracortical and no earlier study used scalp EEG".

5. **Minor. The M04 row has a verdict that does not match its own columns.**
   Text at fault: M04 "Limb imagery: left hand, right hand, feet | Attempted speech (1) | – | standard".
   Evidence: the only earlier closed-loop synthesizer used attempted speech, so the target's choice departs from the listed usual approach rather than matching it. With one prior, neither "ahead" nor "behind" can be met, but a bare "standard" next to a different usual approach misleads readers.
   Fix: keep "standard" but change the note to say why: "Limb imagery is the usual EEG BCI strategy; the one earlier synthesis loop used attempted speech". Alternatively, define the usual approach for M04 as "Limb motor imagery (EEG cursor BCIs)", with its own count.

6. **Minor. The gate is not clean on an independent run.**
   Evidence: `check_review.py` with md/json/slots/bib/notes/verdict/audit and the wiki gives "7 FAIL, 1 WARN". Each FAIL is of the form "M06 is 'ahead': deciding prior <pid> was read but is not cited". The cause is read rows in the shared M06 topic table, some written by other reviews, that sit under alias pids (doi-10.1109-tnsre.2018.2808425, pmc-2784218-wirelesssynth, pmc-12369848-voice-synth-np, isca-bocquelet15_interspeech, ...). Several of these are aliases of works the review does cite ([2], [3], [4], [7]). The others are later works that the audit marks role "prior", which is wrong for a first-demonstration verdict against prior work only.
   Fix: rerun the gate with the intended audit inputs. Map aliases to the cited pid in this review's slug-suffixed keys (without touching published keys), and confirm 0 FAIL before publishing.

Count: 6 findings (1 major, 5 minor).

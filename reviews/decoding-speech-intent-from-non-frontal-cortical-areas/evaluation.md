Evaluator: a language model separate from the writer

# Evaluation: Decoding speech intent from non-frontal cortical areas (doi-10.1088-1741-2552-adaa20)

Version check: the source for this paper is the PMC11822885 JNE Version of Record (received 21 Jun 2024, accepted 14 Jan 2025), so it is the target article. I found no bioRxiv or medRxiv preprint. The only earlier public report is a 2023 BCI Society meeting abstract from the same group (4 participants, 67.2-80%; prashanth-prakash.github.io/publications/2023-bci-society-speech-intent). It is an abstract, not a version of the paper, so first public 2025-01 stands. No linkedin.txt exists in the work dir, so there was nothing to check against it.

Checked: the full target text; Metzger et al. 2022 (pmc-9643551-bravospell) Methods; Soroush et al. 2022 Secs. II-IV; Verwoert et al. preprint (Methods, Results, Discussion); Kanas et al. 2014. I checked every DOI in the reference list against Crossref.

## Findings

1. **Major: the M12 "ahead by design" claim is contradicted by a prior inside the review's own population.**
   - Text at fault:
     - "no earlier detector contrasted intent with an instructed-delay epoch (Appendix)" (Verdict)
     - "none uses an instructed-delay contrast"
     - "a design no earlier detector used" (M12)
     - "instructed-delay or working-memory contrast 0 of 20" and "Rest or silence only 19 of 20" (Appendix; slots.json M12 n=19)
   - Evidence: the review includes Metzger et al. 2022 (Nat. Commun., prior, 2022-11, with source text) among its 20 classified priors. That paper's speech detector was trained on four task-state classes. The paper says: "we labeled each time point in the neural data as one of four classes depending on the current state of the task at that time: 'rest', 'speech preparation', 'motor', and 'speech.' ... the other labels were included during training to help the detection model disambiguate attempts to speak from other behavior" (Methods, Speech detection). Its task is an instructed delay: the target is shown, dots count down, then a green go cue appears. So an earlier detector did separate speech from a cue-plus-delay preparation epoch, and it is not "rest or silence only". Moses et al. 2021 (NEJM, same group, same detector lineage, in the population) very likely uses the same label set in its Supplementary Appendix. The main text in the source does not include the supplement, so this needs checking before reclassifying.
   - What survives: no prior reports the accuracy of an intent-versus-delay contrast as a control, and none does so from non-frontal electrodes. That is narrower than the current wording.
   - Fix:
     - Reclassify Metzger 2022, and Moses 2021 if confirmed, as "delay or preparation epoch used as a training class". Change the counts to 18/1/1 of 20 or similar, in slots.json and the Appendix.
     - Name Metzger 2022 in the M12 section as the closest prior and read it.
     - Either reword `ahead` to "first reported intent-versus-delay accuracy, as a control on non-frontal signals", contrasted explicitly with Metzger's training-only use, or downgrade M12 to `standard`.
     - Change the Verdict sentence to match.

2. **Major: an unstated fact is attributed to the paper.**
   - Text at fault: "every participant had intact frontal cortex and no speech deficit (Sec. 2.1)" (Verdict) and "frontal cortex was intact in all participants (Sec. 2.1)" (claims section).
   - Evidence: Sec. 2.1 says only "No participants had any speech deficits." It does not give the seizure foci of the 8 epilepsy participants or the tumor location of the craniotomy participant. Arrays were placed "at least 2 gyri away from tumor borders" over temporal and parietal cortex, which says nothing about the frontal lobe. Nothing in the paper states that frontal cortex was intact.
   - Fix: "no participant had a speech deficit or a reported frontal lesion (Sec. 2.1)". The point that the method is untested in people with frontal lesions still stands.

3. **Minor: the M12 confound is misstated.**
   - Text at fault: "the delay window, 0.9 to 1 s after the word disappeared, follows no new stimulus (Sec. 2.5)".
   - Evidence: by the review's own description, the delay window comes less than 1 s after a visual event, the word disappearing and the screen going blank. The real difference between the classes is a task-relevant go cue, plus response readiness, against a word offset.
   - Fix: "follows the word's offset rather than a go cue". The Verdict's "follows no go cue" is accurate and can stay.

4. **Minor: the rationale for M05 `standard` does not match the review's own count and leans on the weaker prior.**
   - Text at fault: "because Soroush et al. already detected overt, mouthed and imagined speech from sEEG with narrow motor coverage [3]" (Verdict, M05). The Appendix says: "Electrodes restricted to temporal and parietal cortex with an offset sweep to voice onset: 0 of 20 prior".
   - Evidence:
     - Soroush's models used all sEEG contacts, including frontal ones; they report channels in the middle and superior frontal gyri (Sec. IV). Its "narrow coverage of the motor cortices" sentence explains why few overt-mouthed channels were selected. It is not a non-frontal design.
     - The supporting evidence is Soroush's single-channel temporal detectors, including imagined-mode channels, and Moses 2019's STG-based detection of perceived speech events.
     - For the authors' "has not been previously described", the authors themselves say in the same Sec. 4.1 that prior ECoG studies "have shown hints of increasing HG power in temporal areas during speech production" [2, 48, 57, 58]. They also cite Woolnough et al. 2022, with HG rising 200-400 ms before voice onset in STG and fusiform cortex (Sec. 4.1). Wandelt et al. 2022 and 2024 (target refs 26 and 25) decoded speech from SMG alone, which is parietal.
   - Fix: state why 0 of 20 still gives `standard`: single-channel non-frontal detection exists [3], and only the restriction is new. Credit the authors' own acknowledgment of prior hints. Name Woolnough 2022 and Wandelt 2022 as the closer non-frontal precedents, labelled as cited by the target.

5. **Minor: the Verwoert comparison is labelled "today" and the Appendix overstates an absence.**
   - Text at fault: "the nearest number today is the [concurrent] 60.13% to 93.79%" (Verdict; standing.today is null). Appendix: "none scores an intracranial pre-onset window".
   - Evidence:
     - Verwoert's bioRxiv v1 is dated 2024-12-03, so [concurrent] is correct. A concurrent work is not "today", and standing.today is null.
     - Verwoert repeated its single-channel analysis "for each individual temporal window from -500 ms up until +500 ms". Its Results report that "Neural features just prior to alignment resulted in the largest number of channels significantly detecting speech". Its Discussion adds that it "could not distinguish pre- and post-articulation signals".
     - The 60.13-93.79% figure is a range across 30 people of frame-level balanced accuracy on imbalanced classes. The target's 65.3% is a mean on balanced windows. The verdict "no shared measure" is correct and should stay.
   - Fix: write "the nearest [concurrent] number". In the Appendix, say that Verwoert's lag sweep counts significant channels before alignment, and that the authors say they cannot separate pre- from post-articulation.

6. **Minor: citation volume and issue.**
   - Text at fault: "*Cell Reports*, 2025, 44(7), 116241" (ref 2, and `number = {7}` in the .bib).
   - Evidence: Crossref gives Cell Reports 44(9), 116241, issued 2025-09.
   - Fix: change 44(7) to 44(9) in the md, bib and refs.json. The other DOIs match their titles, venues and years:
     - target: JNE 22(1) 016024
     - Soroush: bioRxiv 2022-08-06; NeuroImage 269:119913
     - Moses 2019: Nat. Commun. 10:3096
     - Moses 2021: NEJM 385:217-227
     - Kanas: TBME 61(4):1241-1250
     - Verwoert preprint: 10.1101/2024.11.29.626019

7. **Minor: an inference is marked as arithmetic and compares unmatched groups.**
   - Text at fault: "so a continuous detector that must reject delay and cue periods would score nearer the 64.33% delay contrast than the 65.3% to 67.5% headline<!--calc-->".
   - Evidence: this is a prediction, not arithmetic. It compares a 5-participant figure with a 9-participant figure. The matched comparison in the same five participants is 67.7% against 64.33% (Sec. 3.4).
   - Fix: "In the same five participants, replacing silence with the delay epoch lowers accuracy from 67.7% to 64.33%<!--calc-->; a detector that must also reject cue and delay periods would likely score at the lower figure". Keep the calc marker only on the subtraction or comparison.

8. **Minor: an incomplete description of the silence window.**
   - Text at fault: "Silence starts 1.5 s after voice offset (Sec. 2.5)".
   - Evidence: in the auditory tasks the silence window started 0.5 s after voice offset (Sec. 2.5).
   - Fix: "1.5 s (0.5 s in the auditory tasks)".

9. **Minor: the count does not support the stated design.**
   - Text at fault: "ECoG over perisylvian cortex, sensorimotor contacts included, during overt or attempted speech (18 of 27 earlier detectors, Appendix)".
   - Evidence: the 18 of 27 counts "overt or attempted speech from ECoG". It does not count sensorimotor coverage.
   - Fix: drop "sensorimotor contacts included", or count it separately with a denominator.

10. **Minor: an inference is stated as fact.**
    - Text at fault: "the authors raise an efference copy as an explanation (Sec. 4.1), which a frontal lesion would remove".
    - Evidence: this is the reviewer's inference. The authors also argue that the wide distribution "suggests that this information may be more than an efference copy signal" (Sec. 4.1).
    - Fix: "which a frontal lesion could remove", and note the authors' own counter-argument.

11. **Minor: an earlier report from the same group is missing.**
    - Text at fault: the Appendix "Target references ..." line makes no mention of the same group's earlier report.
    - Evidence: the 2023 BCI Society meeting abstract reports 4 participants with 67.2-80% speech-intent decoding from temporal and parietal cortex.
    - Fix: list it in the Appendix as an earlier report of the same experiment, merged. It does not move first public.

12. **Minor: process notes in JSON, and length.**
    - Text at fault: verification_status.reading ("Target read in full ... Comparators read at the passages holding the cited facts ...") and open_items ("Seven prior detectors have no source text and are unclassified ...").
    - Evidence: these are process notes, which the writer lessons say to strip from JSON. The body from Verdict to Appendix is 6,988 characters, 7,377 including the title lines, which is at the 7,000 cap.
    - Fix: strip or rephrase the two verification_status entries as findings about the paper. Trimming findings 4 and 7 to the suggested wording keeps the body under the cap.

Confirmed correct:
- the numbers 65.3% (51.9-74.8), 67.5% (54.6-77.8), 64.33 ± 12.1 vs 67.7 ± 8.5, p = 0.007 at -200 ms, p = 0.4, fewer than 60 trials, and 300 ms before onset in the instructed-delay participants;
- Kanas 98.8% in one patient;
- the Verwoert 30 participants and 60.13-93.79%;
- the paper's Sec. 1 citation of Soroush NER (ref 28) and Wandelt 2022 (ref 26);
- standing "no shared measure";
- the [concurrent] label on Verwoert;
- English only; no banned words before the Appendix; `short` has no slot codes.

Count: 12 findings (2 major, 10 minor).

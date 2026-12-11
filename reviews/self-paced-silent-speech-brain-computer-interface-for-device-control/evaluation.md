Evaluator: a language model separate from the writer

# Evaluation: self-paced-silent-speech-brain-computer-interface-for-device-control

Target checked against the medRxiv v1 text (posted 2025-04-10, all sections). The Communications Biology 2026 abstract gives the same headline numbers (97.1%, chance 7.14%, 18 sessions, 11.86 correct decodes per minute). Gates rerun on a copy: check_review 0 FAIL / 0 WARN (body 6,690 characters); verify_quotes 79 found, 0 missing. All 11 DOIs resolve to the stated titles, venues, volumes and pages.

## Findings

1. **Major. Standing: a matched same-participant anchor exists and was missed.**
   Text at fault (Verdict, first sentence; `standing.at_publication` = "no shared measure", `prior_best` = null): "has no shared measure; the nearest numbers are the same participant's 90.59% on 6 self-paced overt commands and 85.18% on 6 cued mimed commands". M04: "The step from 85.18% on 6 cued mimed commands to 97.1% on 14 uncued ones changes decoder, vocabulary, cueing and implant age at once, so no single change earns it".
   Evidence: the target's navigational decoder uses exactly the six commands of Luo 2023, "up, down, left, right, enter, and back" (target Sec. 2.4; Luo 2023 Results). It is mimed, self-paced, and scores 83.78% (95% CI 75.00–86.96, 9 sessions, chance 16.67%). Luo 2023's silent decoder used the same six words, mimed, with the command chosen freely but timed by a 2-s cross. It scored 85.18% (95% CI 76.79–93.75, 8 sessions). So, with the same participant, vocabulary, speech mode and metric, only the timing cue and the detector differ. Removing the cue left accuracy within spread (−1.4 points, overlapping CIs). Accuracy sits below the 90.59% for self-paced overt commands on the same words. The 97.1% figure has no prior on its own 14-word vocabulary. That is the only part that is truly unshared.
   Fix: Rewrite the first Verdict sentence, the `standing` fields and the M04 sentence, for example: "On the one vocabulary shared with earlier work (the same participant's six navigation commands), self-paced mimed control scored 83.78% against 85.18% with a timing cue [2]<!--calc-->, within run spread and below 90.59% for self-paced overt commands. The 97.1% on 14 commands has no earlier result on that vocabulary." Set `prior_best` to Luo 2023 85.18% (six mimed commands, cue-timed, chance 16.73%) and keep `today` null. Drop the 85.18%→97.1% comparison, because it compares different vocabularies.

2. **Major. M04 design count: Angrick et al. 2024 is cued, not self-paced.**
   Text at fault: "5 of 14 allow self-paced attempts in some use"; "Every attempt cued (8)" in the table; slots `matched: 8`; Appendix "self-paced uncued attempts in some use 5 [[10]] …"; extra.json `every_attempt_cued: 8`, `self_paced_any_mode: 5`.
   Evidence: Angrick 2024 (Methods) says: "During the online task, the synthesized output was played to the participant while he performed the same keyword reading task as in the training sessions". In that task, words were "prompted on a computer screen" and he was to "read the prompted word aloud as soon as it appeared". All 180 closed-loop samples are three 60-word prompted blocks. "Spoken at his own pace" refers to pacing within a trial. The review's own boundary says "cued items performed at the participant's own pace within a trial count as cued".
   Fix: every attempt cued 9 of 14 and self-paced in some use 4 of 14 ([3], [2], [8], [9]). Update the body, table, slots (`matched: 9`), Appendix, extra.json and the slug-suffixed audit keys. Keep [10] as an example of high-gamma detection in M06 only.

3. **Major. The M06 confound is stated as fact, but it is an untested inference.**
   Text at fault (Verdict): "The case for beta over high gamma as the detection signal (96.11% against 20.00%) is confounded, because the detection rule looks for a trough while high gamma rises during attempts". M06: "so the test measures the rule, not the band<!--calc-->".
   Evidence: the paper says only that "the algorithm used BE … than when it used HGE" (Sec. 2.3) and "the detection algorithm was applied to BE vs. HGE" (Fig. 3b caption). It never says whether the trough rule was inverted for HGE. The review's own question ("In Fig. 3b, was high-gamma detection simulated with the trough rule?") concedes this is unknown. The inference is plausible. HGE rises in Go trials (Fig. 2c), and the group's own 2023 detector found HGE peaks, not troughs ("local maximum of a 1-s rolling average of channel-averaged HGE", Luo 2023). Still, it is an inference. The paper's separate latency argument also stands and is not addressed: BE changed within 300 ms of the stimulus while HGE did not (Fig. 2d).
   Fix: Verdict: "The case for beta over high gamma (96.11% against 20.00%) lacks its control. The paper applies 'the detection algorithm', a trough finder, to both bands and does not say it was inverted for high gamma, which rises during attempts (Sec. 2.2, 2.3, Fig. 3b). A high-gamma peak rule, which this group used online in 2023 [2], was not compared." In M06, write "if the trough rule was applied unchanged, the test measures the rule rather than the band", and acknowledge the 300-ms latency result. Remove the `<!--calc-->` marker.

4. **Minor. Kunz et al. is prior, not concurrent.**
   Text at fault: "[concurrent] inner speech of cued sentences …" (M04 State of the art); ref 6 "Concurrent … [concurrent]"; Appendix "[Concurrent]: [[6]]"; population cutoff "prior = first public before 2024-10".
   Evidence: the bioRxiv API gives 10.1101/2024.10.04.616375 v1 as posted 2024-10-05. The target was posted 2025-04-10, so the ±6-month window opens 2024-10-10. The month-level cutoff misplaces this paper.
   Fix: label [6] as prior and use a day-level cutoff (2024-10-10). Add Kunz to the prior population under "cued" (cued sentences performed at own pace, by the review's boundary), giving 15 studies with 10 cued after finding 2. Reword the State of the art line accordingly.

5. **Minor. The authors' citation is reported incompletely.**
   Text at fault: "Sec. 1 says silent decoding 'required visual displays of timing cues', citing [[7]]".
   Evidence: Sec. 1 cites refs 17 and 23, which are Metzger 2022 ([7]) and Luo 2023 ([2]). The claim is true for Luo 2023's cross-timed silent decoder. It is false for Metzger 2022's uncued start signal and for Metzger 2023's freeform sentences.
   Fix: "citing [7] and [2]; it holds for [2], whose silent commands were timed by a cross, but not for [7]'s uncued start signal or for [3]'s unprompted silent sentences".

6. **Minor. Day 866 is overstated.**
   Text at fault: "day 862 showed a static menu of all 14 options; only day 866 had none".
   Evidence: Sec. 2.4 says day 866 ran "this time without the options displayed on the screen". It does not say the screen was off or that decoded words were hidden.
   Fix: "only day 866 omitted the option menu; whether decoded words were still displayed is not stated". Consider adding this as a question for the authors.

7. **Minor. The overreach is asserted without quoting the claim it rebuts.**
   Text at fault: "The strongest overreach is display-free control" and the "Screen-free use" bullet.
   Evidence: the authors write "Our participant's BCI use, including initiation of the BCI, did not rely on a screen display" and "This study provides a first proof of principle that an implantable speech BCI can be used to control smart devices directly and without requiring a screen display" (Sec. 1). They also write that "we introduced a new paradigm of speech BCI design that enabled direct control of smart devices without the need for screen displays" (Sec. 3).
   Fix: quote one of these sentences in the bullet, so the reader sees the exact claim set against one session of 13 commands.

8. **Minor. "No shared measure" in M06 contradicts the numbers that follow it.**
   Text at fault: "**State of the art:** No shared measure. The paper reports medians of 0 false and 0 missed detections per minute (upper limits 0.17 and 0.18); the group's high-gamma detector gave 0.19 and 0.19 on overt commands (2023)".
   Evidence: both papers report false and missed detections per minute for the same participant, with near-identical definitions. Only the speech mode differs. Luo 2023's 95% CIs ([0.00, 0.23] and [0.00, 0.20]) overlap the target's ([0, 0.17] and [0.0, 0.18]). "Upper limits" are 95% CI upper bounds.
   Fix: "Same measure, different speech mode: medians 0 and 0 per minute (95% CI upper bounds 0.17 and 0.18) on mimed commands against 0.19 and 0.19 on overt commands [2], with overlapping intervals."

9. **Minor. The authors' home-use claim is quoted in truncated form.**
   Text at fault: "'independent home use' (Sec. 3) is inferred from laboratory sessions".
   Evidence: the full sentence ends "supporting the feasibility of independent home use". The authors claim feasibility, not home use.
   Fix: quote "supporting the feasibility of independent home use", and say that no session took place at home.

10. **Minor. Calculation markers are placed on inferences.**
    Text at fault: "so no single change earns it<!--calc-->" and "so the test measures the rule, not the band<!--calc-->".
    Evidence: neither sentence contains the review's own arithmetic. The marker is for own arithmetic only (review-format rule 8).
    Fix: remove both markers. Place one on the new 83.78% − 85.18% difference (finding 1).

11. **Minor. An internal pattern that bears on the headline is not raised.**
    Evidence: the same architecture scores 97.10% on 14 IoT words but 83.78% on 6 navigation words (Sec. 2.4). That is higher accuracy on the larger vocabulary, which points to word distinctiveness rather than self-pacing as the main driver of the headline. It is a further reason the 97.1% cannot be set against any prior result. Minor slips in the paper: Sec. 2.4 cites "Figure 2b" for the BE/HGE detection comparison shown in Fig. 3b, and Sec. 2.3 says "2.2 prior to peak detection" for a trough detector.
    Fix: add one bullet under "Where the claims outrun the evidence" or a question: "Why does the 14-word decoder outperform the 6-word decoder, and what does per-word accuracy look like (Fig. 4e)?"

12. **Minor. The changed component M06 has no usual-approach count.**
    Text at fault: Appendix "M06 detection features are compared on the detectors read above; no field count is given."
    Evidence: the 14-study population was decided study by study, and the detectors were read ([2], [10], [7], [3], [8]). A design count with a denominator is required for each changed component.
    Fix: give the onset-detection feature count over the online detectors in the population. For example: "high-gamma only, n of N; high gamma plus 0.3–100 Hz low-frequency signals, 1 of N [7]; beta-band trough, 0 of N", with N the number of studies that detect onsets from neural signals. Alternatively, keep `matched` null and state the denominator.

## Points checked and found sound

- M04 `standard` holds. The use-time action (uncued silent attempts with onset found in the neural signal) was demonstrated by Metzger 2023: "volitionally and spontaneously attempted to silently say unprompted sentences, with the neural data aligned to speech onsets detected directly from the neural features". Those were sentences with a language model, not closed-vocabulary commands, so they are a precedent for the action but not for the task. The review says this correctly ("a different task" is implicit in "No study … classifies self-paced silent commands"). The matched six-command comparison in finding 1 confirms no accuracy gain from self-pacing. No earlier or later self-paced silent command classifier was found in the later studies of the population.
- Screen-free control rests on one session (day 866, 12 of 13). The 18 scored sessions displayed the instruction and decoded words (Methods). The review is right that the display-free claim exceeds the evidence.
- All numbers checked against the text: 97.10% (CI 94.31–98.28), chance 7.14%, days 756–819, 18 sessions, 96.11% vs 20.00% over 41 sessions, FP/FN medians, 83.78% over 9 sessions, p = 0.02, day 862 (8/9, 12/13), day 866 (12/13), 15 vocabulary entries with "light" twice, Day-95 baseline. Kunz WERs 24/14/33% and Luo 2023 figures 90.59%, 85.18%, 0.19/0.19 all match.
- The authors' own limitations (one participant, residual articulation, mimed rather than covert speech) are credited to Sec. 3.
- Format: English only; no banned words before the Appendix or in the JSON values checked; `short` has no slot codes; no M12 section; state-of-the-art cells are "–".

Count: 12 findings (3 major, 9 minor).

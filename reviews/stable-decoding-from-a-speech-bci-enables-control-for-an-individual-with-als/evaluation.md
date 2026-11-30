# Evaluator: a language model separate from the writer

Date: 2026-11-30. Target: Luo, Angrick et al., "Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months", Adv. Sci. 10(35), 2304853 (online 2023-10-24; received 2023-07-17; no preprint found).
Version check: `papers/pmc-10724434-stablebci/source/text.txt` is the Advanced Science article itself (PMC10724434, DOI 10.1002/advs.202304853, same title, 20 authors). It is the right version.
Sources read: target full text; Moses 2021 (pmc-8972947-nejmspeech), Moses 2019 (pmc-6667454-qadecode), Metzger 2022 (pmc-9643551-bravospell), Willett 2023 (pmc-10468393-neuroprosthesis), Wandelt 2024 (pmc-11199147-internalsmg), Guenther 2009 (pmc-2784218-wirelesssynth), Leuthardt 2011 (pmc-3701859-ecognetwork), Angrick 2021 (doi-10.1038-s42003-021-02578-0), Ouyang 2026 (pmc-13042181-ecog-als-longitudinal), Card 2024 (pmc-11328962-rapidcal), Leinders 2026 (pmc-13133098-alsnight), Wandelt 2022 Neuron (pmc-9186423-graspspeech), Angrick 2024 (pmc-11053081-als-ecog-synth); the three audit files. All 20 DOIs checked on Crossref.

## Claim check

| # | Claim (location) | Where checked | Result | Note |
|---|---|---|---|---|
| 1 | 90.59% median counts only issued commands (Verdict, M12) | Target §2.2: "percentage of real-time classification results matching the transcriptions when a command was indeed issued" | correct | 95% CI [89.47, 92.00] |
| 2 | Rule turning any command after enter into back (Verdict, M12, §5) | Target §5, Data Preprocessing: "a command after enter would only be considered valid if it were back ... considered them to be back"; disabled in functional control | correct (rule); insufficient evidence that scoring used the post-rule output | The paper does not say whether accuracy was scored before or after the rule. Applying the rule in the chance simulation suggests after. See F9 |
| 3 | Simulated chance 16.16%, rule built in (M12) | Fig. 2a caption; §5 Performance Evaluation | correct | Theoretical 16.67% used for Fig. 4b and functional control |
| 4 | Non-significant slopes (Verdict, M03, Where) | §2.2: y = 0.010x + 88.70, R² = 0.006, p = 0.65; decodes per min p = 0.88 | correct | |
| 5 | 35 sessions; one participant | §2.2 (n = 35, two sessions on each of the first 2 days; Fig. 4b n = 33 days) | correct | |
| 6 | Trained days 77–120, Day-95 normalization, fixed from day 194; 74-day gap (inference) | §2.1, §2.2 | correct | 194 − 120 = 74 |
| 7 | 0.19 false and 0.19 missed detections per min, 1.24 s delay (M04) | §2.2 | correct | |
| 8 | Functional control 86.49%, "simulated real-life settings in laboratory" (M04) | §2.5 | correct | 9 sessions, days 266–285 |
| 9 | Mimed decoder trained to day 225, used from day 236, 2-s cross cue (M04, Where) | §2.5, §5 | correct but incomplete | Used days 236–313 (8 sessions, 85.18%) without retraining. See F10 |
| 10 | Authors concede non-phonating users untested (§3); "more sophisticated, albeit less stable, decoders" (§4) | §3, §4 | correct, credited | |
| 11 | Moses 2021 quote "performed consistently throughout the 81-week study period without daily or weekly recalibration", post hoc, offline | Moses 2021 Results, "Long-term stability" | quote verbatim, correct | |
| 12 | "fixed speech models had already held offline for 81 weeks" (Verdict); "offline frozen-model stability" (Appendix M03) | Moses 2021 Methods (Section S14), Fig. 4, Discussion | wrong | Moses tested whether accumulating training data helped. Its own conclusion: performance "maintained or improved by the accumulation of large quantities of training data over time without daily recalibration". No frozen model is described. See F1 |
| 13 | [2] cited in the target only for decoding and high-gamma features | Target ref. 7 appears only in [6–14] (§1) and [7, 20, 21, 38] (§3) | correct | |
| 14 | M03: 4 of 8 trained or refit in the session or on the day of use | Guenther (Kalman filter trained before each session), Leuthardt (normalizer trained in session), Angrick 2021, Willett ("trained on these data in combination with all previous days' data") | wrong count | Wandelt: "The classifier was retrained after each run of the online task, adding the newly recorded data." That makes 5 of 8, not 4. See F2 |
| 15 | M04: 7 of 8 every attempt cued; Metzger 2022 self-initiated start with cued letters | Metzger 2022 Results, Fig. 1; Moses 2021 Fig. 1; Willett 2023 Methods | correct at trial level | Moses 2021 and Willett 2023 cue the trial, but word attempts inside a trial are self-paced. See F13 |
| 16 | M12: false-positive count in 1 of 8 [10] | Moses 2021 Results | wrong count | Moses 2021: "968 detected attempts were spurious (not associated with a speech attempt)"; "191 attempts were not detected"; "five speech attempts were erroneously detected" in real time. At least 2 of 8. See F3 |
| 17 | M03 SOTA: months 7–11 model 65.9%, no decline "over 554 days"; months 1–6 model 55.7% and declining | Ouyang 2026 Abstract, Results (Fig. 5A) | values correct; condition wrong | 554 days is the test period of the months 1–6 model (tested on months 7–25). The months 7–11 model was tested on months 12–25 (P = 0.23). See F4 |
| 18 | Card 2024: 99.6% on 50 words; 248.3 h over 8.4 months | Card 2024 Abstract; Results, Conversational speech | correct values; conditions missing | 99.6% was on day 1, after 30 min of data, with a language model, scored as word accuracy on sentences. See F7 |
| 19 | Leinders 2026: 245 unintended click-commands per hour; night mode error-free on 79% of nights | Leinders 2026 Abstract | correct | The 245/h is daytime decoders "applied to night data". 79% is over about 1.5 years. See F8 |
| 20 | Tags: [concurrent] Card (medRxiv 2023-12-26), Metzger 2023 (2023-08-23), Angrick 2024 (medRxiv 2023-07-01); prior Willett (bioRxiv 2023-01-21), Wandelt (medRxiv 2022-11-05); [later] Ouyang, Leinders | Crossref | correct | Window ±6 months of 2023-10-24 |
| 21 | Paper measures itself against a cursor BCI with a 2-min baseline [9] (§1); "set against cursor BCIs [9]" (Where) | Target §1, §3 | incomplete | §3 also cites [18] (Brandman 2018), [20] and long-term ECoG stability [3, 20, 33–35], including Moly 2022 and Benabid 2019 (ECoG exoskeleton). See F5 |
| 22 | Home use "rests on lab sessions" (Where) | Abstract; §2.5; §4 | correct; authors partly hedge | §4: "may be one of the first steps in realizing the potential for independent home use". See F16 |
| 23 | Population of 8 prior closed-loop intracranial speech decoders | Wiki sources above | plausible and complete as far as I can establish | Herff 2019, Angrick 2019 and Wilson 2020 are offline, correctly excluded. Wandelt 2022 (Neuron) is offline only. Kunz 2025, Silva 2024 and Tankus 2024 are later. Moses 2019/2021 and Metzger 2022 are distinct designs. Unverified: Kanas et al. 2014 (ECoG real-time voice activity detection) may be offline only |
| 24 | DOIs | Crossref API | all 20 resolve with matching titles, venues and years | Ouyang now has a version of record: JNER, 2026-11-14, 10.1186/s12984-026-02119-y |
| 25 | Process notes, model names | Review and .bib | none found | Notes in the .bib give first-public dates only |

## Findings

1. **Major. Verdict, sentence 3; M03 paragraph ("the idea is not"); Appendix M03 ("offline frozen-model stability").**
   - Evidence: Moses 2021 does not show a fixed model holding for 81 weeks. Its stability analysis (Methods, Section S14; Fig. 4) asked whether adding earlier data to the training set improved accuracy on the final sessions. The Discussion concludes that "decoding performance was maintained or improved by the accumulation of large quantities of training data over time without daily recalibration". The quoted line ("performed consistently ... without daily or weekly recalibration") is correct, but it describes models trained on accumulated data, not a frozen decoder. The quote therefore supports "no daily or weekly recalibration" and "stable signals". It does not support "fixed models held".
   - Effect: Moses 2021 undercuts the motivation (stable ECoG removes the need for daily recalibration). It does not undercut the target's design (one decoder and one normalization frozen early, then used online for 91 days).
   - Fix:
     - Replace "fixed speech models had already held offline for 81 weeks" with "models trained on accumulating data had needed no daily or weekly recalibration over an 81-week study, shown post hoc and offline [2]".
     - In the Appendix, replace "offline frozen-model stability" with "signal stability and the benefit of accumulated training data shown offline".
     - Change "the idea is not" to "the motivation is not; freezing both decoder and normalization online is new among the 8".

2. **Major. M03 usual approach line ("4 of 8"), components table row M03, Appendix M03 tally.**
   - Evidence: Wandelt 2024 (pmc-11199147-internalsmg, online task): "The classifier was retrained after each run of the online task, adding the newly recorded data." That is a refit in the session, not "not stated in the main text".
   - Fix: 5 of 8 trained or refit in the session or on the day of use, citing [4], [5], [6], [7] and [11]. Not stated: 2 (Moses 2019, Metzger 2022). Update the table and the Appendix.

3. **Major. M12 usual approach line ("a false-positive count in 1 of 8 [10]"), table row M12, Appendix M12.**
   - Evidence: Moses 2021 (Results) reports detection errors in both settings:
     - isolated words: "968 detected attempts were spurious (not associated with a speech attempt)" and "191 attempts were not detected";
     - real-time sentences: "five speech attempts were erroneously detected before the first trial in the block".
   - Fix: false detections reported by at least 2 of 8 ([10], [2]). Recast the novelty as follows: the target is the first among the 8 to report false and missed detections per minute during uncued use (inference). Re-read Metzger 2022 for detection errors on its start signal before you state the count.

4. **Major. M03 state of the art line and table row M03 ("65.9% ... without decline over 554 days").**
   - Evidence: Ouyang 2026 (Results, Fig. 5A). The model trained on months 1–6 averaged 55.67% "throughout the 554-day test period", with a decline of −0.0193%/day (P = 2.1 × 10⁻⁴). The model trained on months 7–11 was tested on months 12–25 (Methods) and reached 65.9% with no significant decline (P = 0.23). The 554 days therefore belong to the other model.
   - Fix: "a CNN trained on months 7–11 reached 65.9% on months 12–25 with no significant decline (P = 0.23); the months 1–6 model averaged 55.7% over 554 test days, declining 0.019%/day". In the table: "65.9% (12 classes), no decline over months 12–25". The authors also call the months 1–6 model "relatively stable". Say so in the Verdict, where only its decline is cited.

5. **Major. M03 paragraph ("the paper measures itself against a cursor BCI with a 2-min baseline [9] (§1)"); Where, Framing; Appendix (non-speech BCIs named: [9] only).**
   - Evidence: in §3 the target builds on [18] (Brandman 2018, rapid calibration) and [20], and cites long-term ECoG stability in humans [3, 20, 33, 34, 35]:
     - [3] Vansteensel 2016, fully implanted home click BCI in ALS;
     - [33] Moly 2022, J. Neural Eng. 19:026021, adaptive closed-loop ECoG decoder for long-term exoskeleton control;
     - [17] Benabid 2019, cited in §1.
   - The audit lists Brandman 2018, but neither the review nor its Appendix names it. The rule requires naming priors from the target's own reference list that are missing from the ledger. These are the closest long-term, low-recalibration ECoG decoders, even though they are not speech decoders.
   - Fix:
     - Name [3], [17], [18] and [33] in the Appendix, labelled as non-speech and taken from the target's citations, not counted.
     - Rewrite the framing sentence: the authors cite non-speech ECoG stability and rapid-calibration work (§1, §3), but not the speech-specific stability evidence of [2].
     - The duration Moly 2022 held without recalibration is unverified here. Read it before quoting a figure.

6. **Minor. Verdict, sentence 2 ("Both are standard: no prior ... ran a frozen decoder ..."); M03 and M04 verdict lines.**
   - Evidence: as written, the sentence reads as a contradiction (no precedent, yet "standard"). The review names its repetition (35 sessions plus a mimed decoder) but does not say why that falls short of the rule for `ahead`.
   - Fix: say it directly, for example: "No prior among the 8 did either, but the repetition (35 sessions and a second decoder used for 77 days, in one participant, with no seeds or second subject) does not meet the rule for ahead, so the verdict is standard."

7. **Minor. M03 state of the art ("99.6% on 50 words (2024) [8]").**
   - Evidence: Card 2024 Abstract. The result was on day 1, after 30 min of training data, with a 50-word vocabulary and a language model, scored as word accuracy on sentences. It is not like-for-like with 6-class command accuracy without a language model.
   - Fix: add these conditions and "not comparable with command accuracy".

8. **Minor. M12 state of the art ("daytime decoders gave 245 unintended click-commands per hour").**
   - Evidence: Leinders 2026 Abstract: "When applied to night data, daytime decoders caused ...". This is an attempted-hand-movement click BCI, and the 79% figure covers about 1.5 years.
   - Fix: "daytime decoders applied to night recordings gave 245 unintended click-commands per hour; a dedicated night mode was error-free on 79% of nights over about 1.5 years".

9. **Minor. Verdict sentence 4; M12 paragraph ("the headline absorbs error"); Questions.**
   - Evidence: the paper never says explicitly that accuracy was scored on the post-rule output. Nor does it say whether sub-threshold (missed) attempts enter the denominator. Both are inferred from §2.2, from the rule in the chance simulation (§5), and from the separate reporting of missed detections.
   - The paper also offers a partial internal comparison: in functional control the rule was disabled and accuracy was 86.49% (9 sessions). That task differs, so the comparison is confounded.
   - Fix: mark both points "(inference)". In the question about accuracy without the rule, note the functional-control figure as a confounded partial answer.

10. **Minor. Where, Mimed speech.**
    - Evidence: §2.5. The mimed decoder was used from day 236 to day 313 (8 sessions, median 85.18%, p = 0.92) without retraining. The bullet mentions only the 11-day gap and the cue.
    - Fix: add the 77-day use span. The point that remains is that the gap and cueing differ from the overt condition.

11. **Minor. Where, Stability ("the training window decides decay [3]").**
    - Evidence: Ouyang 2026 has one participant, two training windows, offline syllable decoding, and is [later].
    - Fix: "in later offline data from the same participant, decay depended on the training window [3]".

12. **Minor. Reference 3.**
    - Evidence: Crossref lists the version of record (J. NeuroEng. Rehabil., 2026-11-14, doi:10.1186/s12984-026-02119-y).
    - Fix: cite the version of record as the main entry, with the Research Square preprint as the earlier version. Check that 65.9%, 55.7% and 554 days are unchanged in the published version (unverified).

13. **Minor. M04 usual approach ("Every attempt cued: 7 of 8").**
    - Evidence: Moses 2021 (Fig. 1, "visually prompted with a statement or question") and Willett 2023 ("A computer monitor cued T12 when to begin speaking") cue each trial, but word attempts within a sentence are not individually cued.
    - Fix: "every trial cued" (and the same in the Appendix). The count stays 7.

14. **Minor. Components table.**
    - Evidence: the M12 cell "(pattern match 7)" is ambiguous next to two counts. For M09 ("no confirmation"), functional control required three consecutive enter commands to activate the BCI (§2.5).
    - Fix: "(both pattern match)". For M09: "Enter selects; triple enter activates functional control".

15. **Minor. Usual approach M03 ("one trained on data accumulated over 81 weeks [2]").**
    - Evidence: Moses 2021's real-time sentence sessions used models trained on the data available up to each session. The 81-week accumulation belongs to the post hoc analysis.
    - Fix: "one trained on data accumulated across months, with 81-week stability analysed post hoc [2]".

16. **Minor. Where, Home use.**
    - Evidence: the authors themselves hedge. §2.5 speaks of "simulated real-life settings in laboratory", and §4 says "may be one of the first steps in realizing the potential for independent home use".
    - Fix: frame the point as a gap between the Abstract and the authors' own §2.5 and §4, and credit those statements.

## Items not resolved

- Fig. S10 of Moses 2021 (supplement not in the wiki). It might show a fixed-model test, but the main text does not.
- How long Moly 2022 held without recalibration.
- Whether Kanas et al. 2014 ran online.
- Whether the published Ouyang version changes any number.

## Scores

- Procedure: 6/10. The target was read carefully and its numbers are right. Two of the three prior tallies are miscounted from passages the wiki holds (Wandelt refit; Moses 2021 spurious detections). Priors from the target's own citations were not named. `fulltext_pattern` is null and `recall_sample` is empty in all three audits, yet the Appendix states "Known-item recall 1.0 (4 seeds)".
- Final text: 6/10. The position is clear and the authors' own statements are credited. The central "narrower than written" argument rests on misreading Moses 2021 as a frozen-model result, and the M03 state-of-the-art line attaches 554 days to the wrong model.

Counts: 5 major, 11 minor.

Evaluator: a language model separate from the writer

# Evaluation: Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor (doi-10.1155-2007-94068)

Checked against the target text in full (wiki source, version of record, CC-BY, received 22 Sep 2005, online 27 Sep 2006 per the DOI record), the three topic audits, slots.json, verdict.json, notes.json, claims.md, and the source texts of Interspeech 2005 "Applications of NAM microphones" (isca-heracleous05_interspeech), Interspeech 2005 Lombard (isca-heracleous05b_interspeech), sOc-EUSAI 2005 (naist-4824), SPECOM 2005 (naist-4825), EUSIPCO 2004 (naist-4544), Nakajima Interspeech 2005 (Fig. 7 inspected from the PDF), Takenae 2005 thesis, Graciarena 2004, Jou 2004, and the later NAM papers (Nagai 2009, Heracleous 2009/2010). check_review.py: 0 FAIL, 0 WARN, body 6,991 characters.

Standing check: the 93.9% headline is correctly "level with the best". No matched prior exceeds it: Nakajima et al. 2005 Fig. 7 (soft-silicone types, one male speaker, 400 adaptation / 24 test sentences, 20k) peaks around 93%, below 93.9%; Interspeech 2004 stethoscopic 93.5%. No later item in the population reports a higher speaker-dependent 20k murmur-dictation value (Nagai 2009, Heracleous 2009/2010 have nothing above 93.9%). Numbers checked and correct: 93.9/88.9, 45% fewer errors, 83.7 -> 53.3 (36% relative), 68.4/46.5, 74.9 vs 67.8 (means of 78.4/76.5/69.9 and 64.8/65.8/72.9), 69.9 vs 72.9, 92.1/91.4, 67.3 vs 82.7, Table 3 leads 1.5 and 1.0.

## Findings

1. **Major. Same experiment counted as several priors (all three slot counts and denominators).**
   Text at fault: "11 of 16 earlier body-conducted recognizers use the group's NAM microphone behind the ear, 5 stethoscopic and 6 soft-silicone"; "15 of 18 earlier recognizers ... train or adapt on speech recorded in quiet"; "17 of 18 earlier recognizers accept one speaking mode"; Appendix "18 prior recognizers included (16 with a body-conducted sensor)"; table cells "(15 of 18)", "(17 of 18)", "(11 of 16)"; slots.json matched 15/17/11.
   Evidence: the silicon 93.9% / stethoscope 88.9% experiment (350 adaptation, 48 test, one male speaker) is reported in Interspeech 2005 "Applications of NAM microphones" (isca-heracleous05_interspeech, lines 22, 230, 391), sOc-EUSAI 2005 (naist-4824, lines 154-156) and SPECOM 2005 (naist-4825, lines 29, 328-329). The M05 audit itself records for isca-heracleous05_interspeech "same experiments as the sOc-EUSAI 2005 paper plus keyword spotting; counted as a distinct report". The rules require deduplicating multiple reports of the same experiment. Three reports of one design inflate the soft-silicone count (6), the NAM count (11) and every denominator.
   Fix: merge naist-4824, naist-4825 and isca-heracleous05_interspeech into one study (the Lombard paper stays separate because its Lombard test is a distinct design). Recount: M05 9 of 14 use the NAM microphone (5 stethoscopic, 4 soft-silicone), 4 throat, 1 earplug; M03 out of 16 (with finding 4: 12 quiet only, 3 digitally added noise, 1 not described, 0 Lombard); M04 15 of 16. Update body, table, slots.json `matched`, audits, Appendix and verdict.json. Also check whether ASRU 2003 and Interspeech 2004 (both stethoscopic iterative MLLR, same group) report one experiment, and merge if so.

2. **Major. The noise-robustness overreach is overstated and ignores the paper's own supporting live-noise result.**
   Text at fault: Verdict "The strongest overreach is the abstract's claim of noise robustness: the paper's own live-noise test drops from 83.7% to 53.3% at 60 dBA"; short "the noise-robustness claim fails its own live-noise test"; first bullet of "Where the claims outrun the evidence".
   Evidence: the abstract's claim is that "NAM microphones show robustness against noise", a statement relative to conventional microphones. The murmur live-noise test (Sec. 3.2) has no close-talking or air-microphone control, so an absolute drop of 83.7 to 53.3 neither confirms nor refutes relative robustness. The paper's other live-noise test (Sec. 5, Table 3: 72 NAM utterances recorded with background music and TV news) does support it for audible speech (NAM 93.2/92.9 vs close-talking 91.7/91.9), and the prior Takenae 2005 thesis [12] (Sec. 5, conclusion near line 1020) found the NAM microphone above the close-talking microphone at high noise. The review's second bullet attacks Table 3 for unequal adaptation, which is fair, but the headline says "fails" without acknowledging that the claim has partial support.
   Fix: reword to "For murmur the robustness claim is untested: live noise lowers accuracy from 83.7% to 53.3% at 60 dBA with no conventional-microphone control under the same noise, and the only live-noise comparison with a close-talking microphone (Table 3, audible speech) rests on unequal adaptation." Change `short` to match: "...; the noise-robustness claim is unsupported for murmur."

3. **Minor. Wrong date and source for the first report of 93.9%.**
   Text at fault: Verdict "the same experiment the authors reported in October 2005 [[2]]"; reference 2 note "first report of the 93.9% silicon-NAM result repeated in the target"; verdict.json `prior_best` "first reported 2005-10".
   Evidence: Interspeech 2005 (Lisbon, 4-8 Sep 2005), "Applications of NAM microphones in speech recognition for privacy in human-machine communication" (target ref. [11], pp. 3041-3044; isca-heracleous05_interspeech) already reports 93.9% (abstract and Sec. 3). The Lombard Interspeech 2005 paper also restates it (line 59). sOc-EUSAI is dated 12 Oct 2005 by its DOI record. notes.json p5 already records this.
   Fix: "the same experiment the authors reported in September 2005", cite the Interspeech 2005 "Applications" paper as the first report (add it to References), keep [2] as a further report.

4. **Minor. Takenae 2005 misclassified in M03.**
   Text at fault: M03 audit design "clean only" for naist-msc2005-takenae-nam-noise; body "15 of 18 ... in quiet and 2 add noise digitally".
   Evidence: Takenae thesis Sec. 5.4.1 (lines 1385-1387): for the spectral-subtraction experiments the adaptation data were also given spectral subtraction and superimposed noise before the acoustic model was built, which is training on digitally added noise.
   Fix: reclassify as "noise added to clean training data" and cite it beside [6], [7] (combined with finding 1: 12 of 16 quiet only, 3 added noise).

5. **Minor. Silicone sensor date contradicts the population.**
   Text at fault: "The silicone sensor and its gain over the stethoscopic type date from September 2005 [[4]]"; audit note "soft-silicone NAM recognition first reported 2005-09 (Nakajima et al.)".
   Evidence: the same audit classifies Takenae 2005 (first public 2005-02) as soft-silicone NAM, and the thesis describes the soft-silicone microphone (lines 346-383).
   Fix: "Soft-silicone NAM recognition dates from February 2005 [[12]]; its gain over the stethoscopic type was reported in September 2005 [[4]]."

6. **Minor. Repeated results list leaves out Table 3.**
   Text at fault: "Repeated results. The 93.9% and 88.9% results, the live-noise numbers and the GMM and parallel results appeared in 2004-2005 [[2]], [[5]], unmarked as such." The second bullet then treats Table 3 as this paper's evidence.
   Evidence: EUSIPCO 2004 (naist-4544, lines 201-229, 276-282) has the same Table 3 setup (350 adaptation utterances, 4 iterations, 128 classes vs 100 utterances, 32 classes, 72 test utterances) and the same numbers (94.4/91.7/91.9 and 93.8/93.2/92.9). The Sec. 4.1 Lombard test numbers (67.3/54.2/47.5) also appear in naist-4824 (lines 549-550) and the Lombard Interspeech 2005 paper.
   Fix: add "the audible-speech results of Table 3 [[5]] and the Sec. 4.1 Lombard test [[8]]" to the list, and in the Table 3 bullet note that the comparison was first published in 2004 [[5]].

7. **Minor. Misquotation.**
   Text at fault: 'tuned "after several experiments" with no held-out set named (Sec. 5)'.
   Evidence: Sec. 5 reads "were adjusted after conducting several experiments to select the optimal ones."
   Fix: quote "after conducting several experiments to select the optimal ones".

8. **Minor. "One speaker" and the authors' concession are misstated.**
   Text at fault: Verdict "Every experiment uses one speaker, as the authors concede (Sec. 7)."
   Evidence: the paper uses at least three talkers: a male speaker (Sec. 3.1), a different speaker for the live-noise test (Sec. 3.2, "a female speaker"; "different than the speaker in the previous experiments"), and another female speaker (Sec. 4.1, "other than the previous ones"). Each experiment is speaker-dependent on one talker. What the authors concede is "we conducted only speaker-dependent experiments and we used a relatively small test set" (Sec. 5) and "speaker-dependent applications" (Sec. 7).
   Fix: "Each experiment is speaker-dependent on a single talker with 24-48 test utterances, as the authors concede (Sec. 5, Sec. 7)."

9. **Minor. "New design" for Lombard training needs a boundary, and the absence claims lack a recall sample.**
   Text at fault: Verdict "the one new design, training on Lombard murmur (M03)"; M03 "none trains on speech produced while the talker hears noise"; "new in the population".
   Evidence: training on Lombard speech is an old idea in ASR in general: Lippmann, Martin and Paul, "Multi-style training for robust isolated-word speech recognition", ICASSP 1987 (doi:10.1109/ICASSP.1987.1169544, checked against the DOI record) trains on several talking styles including Lombard speech. The absence scan used only "Lombard". Synonyms such as multi-style, stressed speech, or speech recorded in noise were not searched. None of the three audits records a recall sample for the absence claims (M03 Lombard training; M04 only one integrating system).
   Fix: "new for murmur (training on Lombard speech had been used for normal speech since multi-style training in 1987)", add the reference as prior, extend the scan with synonyms, and record a recall sample in the M03 and M04 audits.

10. **Minor. Table count rendered twice.**
    Text at fault: "Training in quiet only (15 of 18) (15)", "One speaking mode (17 of 18) (17)", "Group NAM microphone (11 of 16) (11)".
    Fix: remove "(N of M)" from the `field` strings in slots.json so the count appears once, or set the field text without the count.

11. **Minor. Incomplete bibliographic data.**
    Text at fault: references 2, 5, 7, 10.
    Evidence (DOI records / target reference list): [2] sOc-EUSAI 2005 pp. 93-97; [5] EUSIPCO 2004 pp. 329-332; [7] Interspeech 2004 pp. 809-812; [10] Interspeech 2004 pp. 1493-1496. All DOIs match their titles, authors and years (checked: 10.1155/2007/94068, 10.1145/1107548.1107577, 10.21437/Interspeech.2004-559, 2005-215, 2005-251, 2004-302, 2004-565, 10.1109/LSP.2003.808549, 10.1109/ICASSP.2011.5947535, 10.1093/ietisy/e89-d.1.1).
    Fix: add the page ranges.

12. **Minor. claims.md is not reliably linked.**
    Text at fault: claims.md rows 1, 3 and 8 carry "t12?, t16?..." with "?" markers. Row 3 (live-noise drop) is linked to the Sec. 3.1 superimposed-noise quote instead of Sec. 3.2. Row 8 (74.9 vs 67.8) is linked to the same Sec. 3.1 quote, not to Sec. 4.2 / Table 2.
    Fix: relink each claim to the notes entry and quote for its own section, and drop the "?" markers.

12 findings (2 major, 10 minor).

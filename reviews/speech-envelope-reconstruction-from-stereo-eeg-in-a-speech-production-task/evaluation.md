Evaluator: a language model separate from the writer

# Evaluation: Speech Envelope Reconstruction From Stereo EEG in a Speech Production Task

Target: doi-10.1109-embc58623.2025.11253269 (IEEE EMBC 2025, first public 2025-07-14). The source text in the collection is the EMBC paper itself (IEEE header and DOI on every page), so the version is right. check_review.py: 0 FAIL, 1 WARN (read budget), body 6,938 characters. DOIs checked: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 and 13 all resolve to the stated titles, venues and years. Published topic tables: append-only rule kept (only `used_by` gained this slug; all new keys carry the slug suffix).

## Findings

**1. Major. Chakrabarti 2015 value misreported; it is the closest matched prior and it changes the standing.**
Text at fault (Verdict, M06 section, `standing.basis`, notes p23): "one of them a linear ECoG model supervised by a co-author that reached 0.04 to 0.20 [3]".
Evidence: 0.04-0.20 is Table 1 (Sec. 4.1), the first model on broadband high gamma. The same dissertation's Table 6 (Sec. 6.2.1, p. 83), with the "exact same feature selection and linear regression technique" on gamma sub-band powers at -200, -100 and 0 ms, gives speech-power (envelope) test correlations A-H of 0.36, 0.59, 0.68, 0.44, 0.32, 0.49, 0.44, 0.55 (range 0.32-0.68, mean 0.48). The text calls this "a vast improvement" over the earlier models. This model is linear and causal (no future context), uses eight ECoG participants, and decodes the same quantity during overt production. It matches or beats the target's non-causal sEEG medians (0.15-0.49). The review names its weakest model and leaves out its best one.
Fix: In the Verdict and M06, write "a causal linear ECoG model from a co-author's laboratory reached 0.32 to 0.68 per participant (mean 0.48<!--calc-->) on gamma sub-band features [3, Table 6]". Add this to `standing.basis` as the matched-decoder anchor: the same linear approach without future context did at least as well in 2015. Correct notes p23. This strengthens `standard` for M06.

**2. Major. The M12 leakage argument hides the outcomes of the contamination tests it cites. Those outcomes are negative for sEEG.**
Text at fault (M12 section and Verdict): "a survey of five centres that included a depth-electrode recording found contamination at three", "the auditory contributions of Fig. 4 may reflect speech processing, leakage or voice timing", "not separated from sound leaking into the 70-170 Hz features".
Evidence:
- Roussel 2020: the only depth-electrode participant (CH2) did a perception task only, not production. Its contamination p was 0.99 (Table, "CH2 … perception … 0.99").
- Verwoert 2022 [4] (10 sEEG participants, same 70-170 Hz features, linear model): "We do not find any significant correlations (p > 0.01) … for any of the participants".
- Kohler 2022 [6]: "The risk of falsely rejecting the hypothesis of acoustic contamination is p < 0.01 for all participants".
- Verwoert 2025 [10]: "None of the 15 participants had a significant correlation". The writer's own JSON (`verification_status`, M12 state_of_the_art value) records "no participant contaminated".
So every sEEG production test in this population (28 participants across three studies) found no contamination, and the review's sentence implies a depth-electrode risk that Roussel did not show. Contamination of their own voice would also not explain auditory-cortex weights: auditory feedback of one's own voice is a real neural response, and the authors already state the dependence on auditory perception.
Fix: Report the negative outcomes ("all three sEEG production datasets tested negative, 28 participants [4], [6], [10]"). Drop "a depth-electrode recording" from the Roussel sentence, or say it was a perception recording with no contamination. Base M12 on what remains: no per-recording test here (cheap, and standard in this group's partner laboratory), and no speech-only or silence-removed correlation, given Verwoert 2022's "mostly driven by … speech versus silence". `behind` can stay (8 earlier decoders ran the test; best read: Verwoert 2022). The conclusion it undoes should then be "the correlations show envelope tracking rather than speech/silence timing", not "auditory areas reflect leakage". In the Verdict's last sentence, replace "sound leaking into the 70-170 Hz features or" with "speech-versus-silence timing, since no test or speech-only score is given".

**3. Minor. The standing basis wrongly says the correlation units differ, and it leaves out the nearest sEEG anchors.**
Text at fault: "with electrode type, decoder and correlation unit differing" (Verdict, `standing.basis`, JSON `open_items`).
Evidence: Both correlations are per sentence. The target gives "one correlation value for each trial" and each trial is one Harvard sentence (Sec. II-E). Anumanchipalli gives "sentence correlation". What actually differs is segmentation (silence share), the sensor, and the decoder (bidirectional LSTM through an articulatory stage). On fairness: Anumanchipalli is a legitimate best prior on the same quantity and metric; it is the highest envelope r in the population. Its r > 0.6 holds for P1-P4 only ("except … all features for P5"), which the review states correctly. No sEEG envelope result exists before the target (checked over the collection for sEEG plus envelope/loudness terms in the main text; Verwoert 2022, Angrick 2021 Comm Biol, Angrick 2021 EMBC, Kohler 2022 and Chen 2024 all score mel-spectrogram bins). The closest sEEG acoustic results are Verwoert 2022 (same features and model, 10 participants, spectrogram r above all 1,000 randomizations, values in a figure only) and Angrick 2021 (0.62 ± 0.15 across spectral bins, one participant, open-loop audible speech).
Fix: Write "with electrode type, decoder and segmentation differing; the matched linear anchor is [3] (finding 1); no sEEG envelope value precedes the paper".

**4. Minor. The "claims outrun" bullet compares across metrics.**
Text at fault: "the cited sEEG decoder reached 0.62 ± 0.15 spectral correlation [5], above every envelope median reported here."
Evidence: That figure is a mean over mel bins for one participant, while the target reports per-trial envelope medians for 8 participants. The rules ban this kind of cross-metric comparison. Verwoert 2022 [4] is the better counterexample to "limited success": the same pipeline beat all randomizations in all 10 participants.
Fix: "The cited sEEG decoders reconstructed spectrograms above chance in all 10 participants of [4] and at 0.62 ± 0.15 spectral-bin correlation in one participant [5]; the paper does not say what 'limited' means."

**5. Minor. The M12 population count misclassifies one cited decoder.**
Text at fault (Appendix and audit `decoder_population_<slug>`): "unclassified 3 (no text in the collection)", with Angrick 2021 (shaft CNN, doi-10.1109-embc46164.2021.9629711) among the three.
Evidence: The collection has its text (sc_text.txt, 24 KB, Maastricht version of record). Its participants "read aloud 100 short utterances", and it has no contamination test and no silent condition, so it belongs under "neither". The target cites it as [26]. Two audit labels are also wrong: "Shigemi 2023 (cited by the target)" and "Ben Ticha 2024 (same group, cited by the target)". Neither appears in the target's 34 references.
Fix: M12 becomes test 8, silent condition only 6, neither 14, unclassified 2, of 28 classifiable. Update the M12 section ("Of 28 classifiable …, 14 have neither"), the Verdict ("8 of 28"), the table cell (14), slots.json (`n` 28, `matched` 14), the JSON design counts and the LinkedIn text. Remove "cited by the target" from the two labels.

**6. Minor. The M12 state-of-the-art cell names a study that the Appendix excludes as a non-decoder.**
Text at fault: table row M12 "[[10]] (2025): contamination test, 15 sEEG participants"; Appendix lists [10] among "analyses without a decoder".
Evidence: Format rule 4 says state-of-the-art cells are only for the same task and condition. [10] does channel-wise correlations and decodes nothing.
Fix: Use Verwoert 2022 [4] (decoder, same features and model, 10 participants, test negative) or Wairagkar 2025 (intracortical, test and removal), or put "–".

**7. Minor. `<!--calc-->` marks an inference instead of arithmetic.**
Text at fault: "The envelope is the feature such leakage would follow most directly<!--calc-->."
Evidence: No arithmetic is involved. It is an unsourced claim; Roussel measures spectral audio-neural correlation in the neural frequency band.
Fix: Delete the sentence. Or, if finding 2 is applied, replace it with the sourced speech/silence point.

**8. Minor. "Trial length … not stated" ignores the stated 4 s window.**
Text at fault: "here trial length and its share of silence are not stated (Sec. II-B)"; Question 1.
Evidence: Sec. II-B gives "A response time of 4 seconds was given between prompts". What is missing is the boundary of the scored segment and its silence share.
Fix: "the scored segment is not defined beyond a 4 s response window, and its share of silence is not given (Sec. II-B)".

**9. Minor. A prior practice from the co-author's own laboratory is missing from M12 and "needs next".**
Evidence: Chakrabarti 2015 repeated its envelope analyses "with the silence periods … removed from both ECoG activity and the speech power" (Sec. 4.1 footnote; Sec. 6.1 footnote; Appendix). This is the control the review asks for in "What the field needs next" (M12, "correlations on speech frames only"). It already existed in 2015 in a dissertation directed by a target co-author.
Fix: Add to the M12 section: "the co-author's 2015 laboratory work already reported envelope decoding with silence removed [3]; the target does not".

**10. Minor. Process notes in JSON and References.**
Text at fault: `verification_status.open_items` "The same group 2024 EMBC paper is described from its abstract" and "so the envelope values are compared across correlation units"; reference 11 "(abstract)".
Evidence: The writer lessons ban process notes in JSON, and "described from" is close to the banned "described through". The correlation-unit remark is also wrong (finding 3).
Fix: Drop both sentences from `open_items`. Drop "(abstract)" from reference 11 or replace it with a substantive description.

**11. Minor. The LinkedIn text inherits findings 1, 2 and 5 and misstates the eight tests.**
Text at fault: "eight earlier decoders tested whether sound leaks into the 70-170 Hz neural features"; "the auditory-cortex contributions it reports are not separated from leakage".
Evidence: The eight tests used their own recordings and features: intracortical arrays (Wilson 2020, Wairagkar 2025), ECoG and sEEG. Most did not use 70-170 Hz features. No denominator is given, and every sEEG test came back negative (finding 2). The standing line also omits the 2015 linear causal 0.32-0.68 anchor.
Fix: "That sits below r > 0.6 per sentence from high-density ECoG in 2019, and a 2015 linear ECoG model from a co-author's laboratory already reached 0.32 to 0.68 without future context. … Eight of 28 earlier decoders tested their recordings for acoustic contamination (all sEEG tests negative); this paper neither tests nor scores speech frames alone, so its correlations may mostly track speech versus silence."

**12. Minor. The M12 tier label does not match the count type.**
Text at fault: slots.json M12/M06/M05 `matched_tier` "pattern match (unique studies)".
Evidence: These counts are per-study labels over a drawn population of 30 (or 27/28). They are not keyword-match totals. The Appendix itself says "labels per study". The shared M12 table's own topic counts (6,960 / 618) cover any signal and are a different denominator. They are correctly not used as the table count.
Fix: Keep the tier label the renderer requires, but state in the Appendix that the table counts are design counts over the 30-decoder population, not the 618 keyword matches. Partly done already; make it explicit for M12.

Checks with no finding: the target's quotes ("strongest contributions from auditory and motor areas", "Prior work has achieved limited success…", the non-causal and auditory-perception caveat, 0.15-0.49) match Sec. I, III-A and IV. Anumanchipalli's r > 0.6 for all but P5 matches its text. Chen's 0.798 for nine sEEG-only participants is in the first public bioRxiv version. Verwoert 2022's "mostly driven by … speech versus silence" matches. Chakrabarti's director and the claim that ANNs did not help with the envelope match. Timing labels: all prior items are first public more than 6 months before 2025-07. No sEEG envelope decoder exists before the target, so no stronger matched prior was missed beyond finding 1. The M06 `standard` verdict holds, and finding 1 reinforces it. The M05 counts (20/6/3/1) and M06 counts (23/4/1/2) sum to 30. English only; no pipeline words before the Appendix.

12 findings: 2 major, 10 minor.

Evaluator: a language model separate from the writer

Evaluation of silent-speech-command-word-recognition-using-stepped-frequency-continuous-wave-radar (wiki pid doi-10.1038-s41598-022-07842-9), 2026-12-12. Work dir: /home/user/lw/silent-speech-command-word-recognition-using-stepped-frequency-continuous-wave-radar/.

Checked against the target source text and PDF (Fig. 6 bar labels read from the rendered page 8), the Lee and Yu 2025 source text (arxiv-2509.26409), the 2024 RFID smart-mask, metasurface, Lip-Siri and Wi-Fi CSI sources in the collection, and the DOI registry for 8 references.

Confirmed: 99.17 = mean of 99.67 and 98.67 and 88.87 = mean of 95.13 and 82.60 (Fig. 6, green bars, validation from training sessions); set 5 for both speakers gives 98.50 / 87.70; speaker 2 falls from 98.67 to 82.60; error rates 0.83 / 11.13; every word "recorded (vocalized)" (Methods, Study design) and the authors' concession (Discussion); manual endpointing "on the basis of the audio data" for all utterances (Methods); Table 3 values (92.8 for RBS on 10 words, sEMG 108 words trained vocalized and tested subvocal, 9 to 2500 words); 2.7 Hz sweeps of the 2018 system (Introduction); 81.79% and 76.50% for the concurrent systems. All 8 DOIs checked match their titles, venues and years. Chronology labels are right: RaSSpeR (2021-08-30) is just over 6 months before 2022-03-09, so it is prior; Ferreira 2022 (2022-01) and Amini Digehsara 2022 (2022-09-18) are concurrent.

## Findings

1. **Major. A stronger-vocabulary RF prior is missing from the population, and the standing claim overstates.**
   Text: "on a vocabulary five times larger than the best earlier result, 92.8% on 10 vocalized digits" (Verdict); "Prior population: 6 unique studies"; "antennas on the skin 1"; "4 of the 6 earlier radio-frequency speech recognizers sense the face from a distance".
   Evidence: Wang, J. et al., "RFID Tattoo: A Wireless Platform for Speech Recognition", Proc. ACM IMWUT 3(4), 2019, doi:10.1145/3369812 (extended abstract: IJCAI 2021, 4849-4853). Wafer-thin RFID tags are attached to the facial skin and read by a remote reader. It reports about 86% on the 100 most common English words over 10 users, including utterances with no sound. It meets the review's own inclusion rule ("RFID or backscatter", RF elements on the face), it is first public in 2019, before the 2021-09 cutoff, and the collection already cites it: the 2024 smart-mask paper that the Appendix lists ([12], ref. 14 there: "RFID tattoos ... attached around a user's face ... 86% accuracy with 10 users"). With it the prior population is 7. The skin-mounted count is 2 of 7. The best earlier vocabulary is 100 words, not 10. The 99.17% is still the highest accuracy, but on half that vocabulary and under a different protocol, so "new best" holds only as "highest accuracy among RF word recognizers, on 50 words".
   Fix: add RFID Tattoo to the population and the references, and read its evaluation section. Recount: contactless 4 of 7, skin-mounted 2 of 7, skin transmission between antennas at speech rate still 0 of 7, because the tags backscatter to a remote reader. Rewrite the standing as "highest accuracy of any earlier RF word recognizer (92.8% on 10 digits; about 86% on 100 words with skin-mounted RFID tags, 2019), though on half the vocabulary of the largest earlier set". Drop "five times larger". Update standing.prior_best and basis in verdict.json. WiHear's accuracy and vocabulary should also be stated, since it is in the population.

2. **Major. "Passed by 91.1%" (Lee and Yu 2025) is not a matched comparison, and the State of the art cell breaks the same-condition rule.**
   Text: "on held-out sessions its 88.87% has been passed by 91.1% on 50 words from one participant (2025)" (Verdict); "With sessions held out, [later] work reaches 91.1% ... against 88.87% here" (M05); M05 sota cell "91.1%, 50 words, one participant, held-out sessions"; verdict.json today.
   Evidence: in Lee and Yu (Sec. II-A, Sec. III), a contactless radar sits 5-10 cm from the lips. A positioning mechanism checks placement "before each pronunciation", so there is no antenna re-attachment, which is the very variability the target's inter-session test measures. There is one repetition per word per session. Each fold trains on 16 sessions and validates on 3, against 2 training sessions here. Lee and Yu use English words with one participant, against German words with two speakers. Their voicing is not stated, and the title says silent. The review itself argues that silent priors are "a different task" ("Where the claims outrun the evidence", first bullet), so it cannot also count a silent-titled system as passing a vocalized one. The training data differ eightfold in sessions, and the 2.2-point gap is smaller than the 12.5-point spread between the target's two speakers.<!--calc-->
   Fix: write the today clause as "no later RF recognizer reports a higher accuracy on 50 or more words; the closest later held-out-session result, 91.1% on 50 words (contactless IR-UWB, one participant, 16 training sessions, no re-attachment) [5], is not matched". Set the M05 sota cell to "–", or to the matched within-speaker clause only. Change verdict.json today to match.

3. **Major. The M05 `ahead` rests on deciding priors that were not read.**
   Text: "ahead by design: none of the 6 earlier radio-frequency speech recognizers measured transmission between antennas on the skin at speech rate"; "the group's own 2018 system swept at about 2.7 Hz and classified static phonemes".
   Evidence: the design boundary is drawn by the qualifier "at speech rate", and it exists to exclude Birkholz et al. 2018. That paper is described only through the target's Introduction. The Appendix "Read in full" list contains only the target, [4] and [3], and verification_status says Eid and Wallace, Birkholz and WiHear have no source text. "Static phonemes" is not in the target. The target says "25 German context-dependent vowels and consonants". SKILL.md step 4(a) requires the deciding priors named in the text to be read. The 2.7 Hz figure itself is reliable because it is the target's own statement.
   Fix: read Birkholz 2018 (TASLP 26(12), an author copy is likely on the group's site) at its acquisition and stimulus passages and add a read entry. Otherwise reframe the verdict as rule (c), first demonstration: "first word recognizer from transmission between skin-mounted antennas, made possible by 100 Hz sweeps; the closest prior, the group's 2018 system, swept at about 2.7 Hz and classified 25 phonemes (target, Introduction)". Drop "static" unless the 2018 text supports it. Also read RFID Tattoo (finding 1), the closest skin-mounted counterexample.

4. **Minor. "A fixed set changes it by about one point" holds only for one fixed set, which was itself chosen on test accuracy.**
   Text: "though a fixed set changes it by about one point" (Verdict); "With feature set 5 for both speakers the means become 98.50% and 87.70%, so the conclusion stands" ("Where the claims outrun the evidence").
   Evidence: Fig. 6 shows that set 5 is speaker 1's test-best. With set 6, speaker 2's test-best, used for both speakers, the inter-session mean becomes (42.80 + 82.60)/2 = 62.70%.<!--calc--> The one-point bound is therefore conditional on a choice that also looked at test data.
   Fix: "fixing set 5, speaker 1's best, for both speakers costs about one point (98.50% / 87.70%); fixing set 6 drops the inter-session mean to 62.70%<!--calc-->, so the headline depends on a test-informed choice among six sets."

5. **Minor. The test-selection claim cites only the Fig. 7 caption, which covers the inter-session matrices.**
   Text: "The headline also takes, per speaker, the feature set with the best test accuracy (Fig. 7 caption)".
   Evidence: the claim is correct. The multi-session choice comes from the stars in Fig. 6 ("best-performing feature set in each category") and from Results ("best-performing feature sets (i.e., set 5 and 6 ...)"). The paper also states that hyperparameters were chosen on validation accuracy, and that "the sub-optimal test accuracy was reported nonetheless" (Methods, Evaluation procedure). Fairness requires crediting that.
   Fix: cite "(Fig. 6 stars; Results; Fig. 7 caption)" and add one clause: "hyperparameters were chosen on validation data, and sub-optimal test values were kept (Methods)".

6. **Minor. Two senses of "within speakers" are mixed.**
   Text: "today no later radar recognizer reports more on 50 or more words within speakers"; "within speakers unchanged at 99.17%".
   Evidence: Lee and Yu's leave-one-session-out test is also within one speaker. The intended contrast is mixed-session random split against held-out session.
   Fix: write "with sessions mixed in training and test" in place of "within speakers".

7. **Minor. The M06 verdict contradicts its own usual-approach cell.**
   Text: M06 row "Magnitude and phase-delta spectra into one BiLSTM layer | Engineered radar features with template matching or classical classifiers | – | standard".
   Evidence: the paper departs from the stated radar usual approach. It replaces template matching (Eid and Wallace; Shin and Seo MD-DTW, notes s7) with a learned recurrent classifier. The note justifies `standard` only through other signal types. With one setting definition across slots, either the usual cell should be cross-signal ("learned sequence classifiers, common for articulatory signals") or the verdict needs to say why the departure is not credited.
   Fix: change the usual cell to the cross-signal practice that the note invokes, or keep the radar cell and state in the note that the BiLSTM is a standard tool imported from other signals. The authors call it "a somewhat standard classifier" (Discussion).

8. **Minor. The M12 cell understates the test-informed selection.**
   Text: M12 usual "Within speaker inside one session", verdict standard, note "per-speaker feature choice on test data costs about one point".
   Evidence: see finding 4. The paper exceeds the usual design with held-out sessions, and it selects features on test data. The note's "about one point" carries the same conditional error.
   Fix: change the note to "held-out sessions after re-attachment exceed the usual single-session design; feature set chosen on test accuracy (Fig. 6)".

9. **Minor. Process wording in the JSON.**
   Text: verification_status.priors_without_source_text "... are described from the target and later papers that cite them".
   Evidence: this is close to the banned "described through", and it is a process note. The "figure_values" entry is also a process note.
   Fix: remove both entries, or reword them as plain data without the reading process.

10. **Minor. An irrelevant reference in the Appendix.**
    Text: "other entries of the topic table: [[12]], [[13]]". [13] is Tang et al. 2024, textile strain sensors.
    Evidence: strain sensors are not RF and fall outside the inclusion rule. The reference is cited nowhere else.
    Fix: drop [13] from the Appendix and the references.

11. **Minor. An Appendix number has no read source.**
    Text: "77% on voiced digits" (GEMS, Jellyman et al. 2008).
    Evidence: the number traces only to the topic-table tally. It has no notes entry, and GEMS has no source in the collection. The protocol (speaker set, noise, whether the radar was combined with audio) is not given, and the number sits in a list of "earlier word accuracies" that supports the standing.
    Fix: add the condition from the EUSIPCO paper (the URL is in refs), or drop the value.

Not faults: all components except M05 are correctly kept to table rows; the M12 section is not raised as a ritual; no internal tag names appear before the Appendix; the body is about 6,900 characters with citation links counted as [n], inside the 2,500-7,000 range; `short` has no slot codes.

Count: 11 findings (3 major, 8 minor).

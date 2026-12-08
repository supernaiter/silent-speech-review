# Evaluator: a language model separate from the writer

Review: silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface (Florescu et al., Interspeech 2010, doi:10.21437/Interspeech.2010-195).
Checked against: the target's source text (all sections, Tables 1–4, references), Maier-Hein et al. 2005 (Sec. 3.1, 4.3, Tables 5–6), Janke et al. 2010 (Sec. 3.2, 5), Toth et al. 2009 (Sec. 2), Denby et al. 2011 (Sec. 1, 3.1, 3.2), Ribeiro et al. 2021 (Sec. 3.1–3.3, Table 1), Beeson and Richmond 2023 (Sec. 4–5, Table 2), Hueber et al. 2009 Interspeech and 2010 Speech Communication (Sec. 2), the ISSP 2008 acquisition paper, the three audits, and the published reviews of Maier-Hein 2005, Ribeiro 2021, Hueber 2010 (Speech Communication), Eigentongue 2007, Hueber 2011, Hueber and Bailly 2016, Tao and Busso 2014, and the published M04 overt-to-silent-transfer and M12 ultrasound-recognition-test-condition tables.

Findings: 15 (High 2, Medium 7, Low 6). Body is at 6,993 of 7,000 characters, so each fix below names a cut of similar length.

## Verified without finding

- Target identity: the source text is the Interspeech 2010 paper itself (first-page footer "10.21437/Interspeech.2010-195", pp. 450–453). The SHA-256 in extra.json (ae6b4365…) matches the PDF. Authors, including Antonia Colazo-Simon (split across the footnote in the text), match the first page. The wrong DOI (…2010-96) and the wrong six-author list in one wiki folder, and the wrong authors (Cernak, Trajcevski) in another, appear in no output.
- Table 2 arithmetic: losses 81 − 33.8 = 47.2 and 75.3 − 45.7 = 29.6. Error ratios (100 − 45.7)/(100 − 75.3) = 2.20 and (100 − 33.8)/(100 − 81) = 3.48. Recovery (64.5 − 45.7)/(75.3 − 45.7) = 64% and (65.3 − 33.8)/(81 − 33.8) = 67%. Cross-score gaps 11.7 and 11.9. Chance 1/50 = 2%.
- Ribeiro 2021, Table 1, TaL1 speaker-dependent fMLLR: silent 38.42, modal 29.59, so the ratio is 1.30. Beeson and Richmond 2023, Table 2, "+ Low pass filt" fMLLR: voiced 26.87, silent 47.15.
- Maier-Hein 2005, Table 5 averages: non-audible 96.8, audible 98.1, audible-on-non-audible 73.8. Janke 2010: 62.13% against 54.36%.
- PCA basis: "5,500 frames, randomly selected from the training set" (Sec. 4.1), with no mode stated. Fusion weight: "cross-validation test was performed on one speaker recording set" (Sec. 4.2.1). The 2-reference against 3-reference asymmetry is in Sec. 4.2.2. Sec. 5 uses "significantly" with no test. Order and sessions of the repetitions are not given in Sec. 3. Eq. 4 uses n recordings.
- Chronology: prior window before 2010-03; Wand and Schultz 2011 (BIOSIGNALS, January 2011) is [concurrent]; Denby 2011 (ISSP, June 2011) is [later]; Janke 2010 (B-Interface, January 2010) and the Speech Communication paper (online 2009-11) are prior. All reference DOIs match the source first pages or footers.
- Reused tables are append-only. M04 overt-to-silent-transfer and M12 ultrasound-recognition-test-condition differ from the published files only in appended read_fulltext and used_by entries and in new target-suffixed keys. No published key, tally or candidate decision changed.
- M05 prior population: 7 unique studies after merging versions (ICASSP 2007, ICPhS 2007, Interspeech 2007, the two Interspeech 2008 papers, Interspeech 2009, Speech Communication 2010). Each states HATS. The 2008 ISSP paper lists "a helmet arrangement" as an option.

## Findings

### 1. High: "the first imaging instance" is contradicted by the target and by the review's own Appendix
- Location: Verdict, sentence 2 ("this is the first imaging instance"). Also M04 Usual approach ("The paper repeats the 2005 design … citing only Hueber's thesis") and Appendix M04 ("Same-group earlier: a preliminary result in Hueber's 2009 thesis").
- Evidence: Sec. 5 of the target says the cross-score loss "concurs with a preliminary result cited in [4]". Ref. [4] is Hueber's 2009 PhD thesis on ultrasound and video imaging. An earlier ultrasound overt-to-silent result therefore exists from the same group, and the Appendix already names it. The rule requires same-group priors from the target's reference list to be counted and named with a label. "First" is safe only for peer-reviewed papers in the ledger.
- Fix: replace "this is the first imaging instance" with "imaging first appears in Hueber's 2009 thesis, the paper's ref. [4]" (about +20 characters). To compensate, cut "crossed word recognition with training in each manner [2], EMG-to-speech [4], and silent-specific models against cross-modal testing [5]" to "crossed tests [2], EMG-to-speech [4], silent-trained models [5]".

### 2. High: the 2005 EMG study is used as a control the published review says it lacks
- Location: Where the claims outrun the evidence, bullet 1 ("the 2005 EMG study recorded both manners in one session with unchanged electrodes [2]").
- Evidence: Maier-Hein 2005 Sec. 3.1: "the two were recorded in series without the electrodes being moved". The published review of that paper (M04) says "mode is confounded with block; the 23.0-point drop is an upper bound on the mode effect". The present bullet sets the 2005 design against the target's confound as if it removed it. It has the same series confound, so the two reviews contradict each other on one fact.
- Fix: "…; the 2005 EMG study shares the confound, pairs recorded in series [2]." This is about the same length.

### 3. Medium: the 100% silent-digit rebuttal omits its conditions and the authors' own caveat
- Location: Verdict, last sentence ("the group later reached 100% on silent digits with vocalized templates after practice [3]").
- Evidence: Denby 2011 Sec. 3.2 used 10 English digits (chance 10%, against 2% here). It had one speaker, one vocalized template per digit, DCT features rather than PCA, and an online demonstrator. It reported no trial count and says only "After a little practice, a 100% digit recognition rate could be achieved". Sec. 6 of the target already proposes "initially train models on vocalized speech, and then use model adaptation" and lists the effect of "learning" as future work. The rule says the authors' caveats must be credited before they are criticised. The [later] label is also missing from the Verdict sentence.
- Fix: "…outruns a test without practice, as Sec. 6 concedes; the group's [later] one-speaker demonstrator reached 100% on 10 silent digits with vocalized templates [3]." To compensate, drop "(Sec. 5)" after "directly" and cut "Calling vocalized data unusable" to "Ruling out vocalized data".

### 4. Medium: the EMG recovery comparison does not give the conditions on either side
- Location: M04, paragraph 3 ("In EMG, matched training recovered nearly all of it (98.1% audible, 73.8% cross, 96.8% non-audible; Table 5 of [2]); silent-specific models cut WER from 62.13% to 54.36% [5]").
- Evidence: Maier-Hein used 10 English digits, 3 speakers, 40 exemplars per word and HMMs, with matched scores from within-session round robin. The target used 50 French words, 4 speakers, and DTW against 2–3 templates. Janke used continuous sentences, 8 speakers, a 108-word test vocabulary, a trigram LM and WER, and the 54.36% is cross-modal labelling, which is retrained on silent EMG. With such different starting points, "nearly all" against 64–67% does not rank.
- Fix: insert "(10 digits, 40 exemplars per word)" after "In EMG" and "(sentences, trigram LM)" after "[5]". To compensate, cut "Silent-to-silent stays below vocalized-to-vocalized on both rigs (Table 2), a gap" to "The silent-silent gap (Table 2)".

### 5. Medium: the M05 mounting-effect inference uses the overlapping intervals the review rejects for parity, and the fixed rig is not HATS
- Location: M05, paragraph 3 ("The rigs differ where M04 lies … part of the cross-mode loss is a mounting effect (inference)"). Also Verdict sentence 4 ("cross scores about 12 points apart").
- Evidence: The cross intervals overlap: helmet 42.2 ± 8.8 (33.4–51.0) against fixed 30.5 ± 5.4 (25.1–35.9), and 45.7 ± 7.4 against 33.8 ± 7.1. The review cannot reject parity because intervals overlap and then assert a difference from intervals that also overlap. The direction is also mixed: the fixed rig is 5.7 points better vocalized-vocalized (81 against 75.3). The fixed rig is not the field's HATS either: "since the head is free, some relative movement can occur", and it uses repositioning between sessions (Sec. 2.1). Any rig effect is therefore helmet against this table rig, not helmet against HATS.
- Fix: "Cross scores differ by about 12 points (Table 2) with overlapping intervals and an opposite 5.7-point vocalized gap, so neither parity nor a mounting effect is shown; the fixed rig leaves the head free (Sec. 2.1), unlike HATS." This replaces the two sentences at roughly equal length.

### 6. Medium: the M05 verdict rests on results, and the helmet's source in the target's own references is not named
- Location: M05 Usual approach, Verdict line ("Verdict: standard; new for ultrasound decoders, parity not shown"), and the Appendix M05 setting.
- Evidence: The rules say to judge the protocol, not the results. The paper's helmet is the Articulate Instruments device evaluated in Wrench, Scobbie and Linden, "Evaluation of a helmet to hold an ultrasound probe", Ultrafest IV 2007, which is the target's ref. [7] and is cited in Sec. 2.2. The target's refs. [5] and [6] (Stone 2005; HOCUS, Whalen et al. 2005) describe other ways of holding the head and probe. These priors are in the target's reference list but not in the ledger, and they must be named with a label. M04 uses an any-signal population while M05 is limited to ultrasound decoders, and the narrower boundary is not justified.
- Fix: in the Verdict line, "Verdict: standard: the helmet came from phonetics (the paper's ref. [7], Wrench et al. 2007) and the group had listed it [10]; new among decoders (Appendix)." In the Appendix M05 setting, add one clause: "boundary: ultrasound decoders, because probe holding is specific to ultrasound." To compensate, drop "which had listed a helmet as an option [10]" from the Usual approach line, since it moves to the Verdict line.

### 7. Medium: the M05 state-of-the-art line overstates ("default") and is from 2011, not today
- Location: M05 State of the art and the table row M05 ("94% silent dialing, one speaker, 2011").
- Evidence: "helmets became the default" rests on one corpus (TaL) and on a mention count (38 of 94 studies across all years, Appendix), not on a design count. Denby 2011 Sec. 3.1 reports 94% after training on silent data: cross-word triphone HMMs, a 47-word task grammar, 100 test instructions, offline. That silent training is the condition that matters against M04, and it is not stated. Later helmet-recorded decoders are already in the review: Ribeiro 2021 on TaL with the UltraFit helmet, 38.42% silent WER. One of them would be the state of the art today.
- Fix: "**State of the art:** TaL speakers wore the UltraFit helmet [11] [later]; on it, 38.42% silent WER, one speaker [6] [later]. In 2011 the group's lighter helmet gave 94% on silent-trained dialing, one speaker, task grammar [3] [later]." This is about the same length.

### 8. Medium: the state-of-the-art conditions on M04 are incomplete
- Location: M04 State of the art.
- Evidence: Ribeiro 2021's speaker-dependent result is one speaker (TaL1), 106 test utterances per mode, trained on 5 sessions. Beeson 2023 used DeepLabCut articulator points, fMLLR and a bigram LM. Its Sec. 5 says the LM weight was chosen as "the best WER found in each condition", which is selection on the test set. Its ratio, 1.75 (inference), is not given, although the review gives 1.30 for Ribeiro. The target-side ratio does not say which cross cell it uses (silent test against vocalized reference) or that error means 100 − accuracy.
- Fix: "38.42% silent against 29.59% modal WER, one speaker, matched sentences …"; "multi-speaker in 2023, 47.15% against 26.87% (ratio 1.75; LM weight tuned on test) [7]"; "Here the silent-test error ratio is 2.2 …". To compensate, cut "speaker-dependent ultrasound plus lip video with modal-only training" to "ultrasound plus lips, modal-only training".

### 9. Medium: Table 1 lists "en" twice, so the corpus has 49 distinct words
- Location: Not raised anywhere. It belongs in M12 (chance) and Questions.
- Evidence: Table 1 of the target has "en" in row 6 ("à en dire tout si") and again in row 9 ("ne au mon en heure"); confirmed in the PDF layout. With two identical classes, a correct "en" test can match the other "en" template and be scored wrong. That caps attainable accuracy below 100%, makes chance 1/49, and conflicts with "50-word corpus" and L = 50 in Eq. 3.
- Fix: add the question "Table 1 lists 'en' twice; were the two scored as one class?" To compensate, cut the question "What are the per-speaker scores?" and fold it into the PCA question: "Which mode's frames formed the PCA basis, and what are the per-speaker scores?"

### 10. Low: the 47.2 against 29.6 point losses lack relative change and starting points
- Location: Verdict, sentence 3.
- Evidence: The two rigs start from 81% and 75.3%. The relative losses are 58% and 39% (inference). The published Ribeiro 2021 review already quotes this target's loss as "a 39% relative loss". The writing rule requires relative change as well as absolute.
- Fix: "the fixed rig loses 47.2 points (58% relative) where the helmet loses 29.6 (39%; inference; Table 2)". To compensate, cut "The cross-mode loss is real, but its size" to "The loss's size".

### 11. Low: the M04 table cell shows "(confirmed 1)" against "3 studies" in the text
- Location: 13-components table, M04 row. slots.json M04 has n = 3 and matched = 1.
- Evidence: The text's usual approach is 3 overt-to-silent studies. The cell renders the crossed-design subset 1 of 3 as the usual-approach count. The published Maier-Hein review shows "3 confirmed" for the same topic.
- Fix: set matched = 3 with field "Overt-trained decoder tested on silent data", or write the cell as "…; crossed design 1 of 3". No body text changes.

### 12. Low: the M12 usual approach reads as one speaker per study, and an appended audit value is wrong
- Location: Table row M12 ("One speaker, vocalized test only (confirmed 4)") and the appended audit key dated_counts_<slug>.more_than_one_speaker = 0.
- Evidence: Hueber et al. 2010 (Speech Communication) Sec. 2 records "continuous speech from each of two speakers" (speakers A and B), with one model per speaker. "One speaker per model" is correct; "One speaker" is not. The appended key is new and therefore still editable.
- Fix: table field "One speaker per model, vocalized test only". Set more_than_one_speaker to 1 (Speech Communication 2010), or drop the key. The M12 body sentence ("each modelled one speaker") is fine.

### 13. Low: banned wording in the Appendix and in a new table value
- Location: Appendix M04, M05 and M12 ("term search 33 / 94 / 38 unique studies"). M05 audit usual_approach.note ("term-search matches 38 of 94"). extra.json keys term_search_unique.
- Evidence: "term search" is on the banned list. The allowed tier label is "pattern match".
- Fix: replace "term search" with "pattern match" in all three Appendix entries and in the M05 note. Rename the extra.json keys to pattern_match_unique if the schema allows.

### 14. Low: "Where the claims outrun the evidence", bullet 3 is not an overreach, and its consequence is misstated
- Location: bullet 3 ("The 2-against-3 reference count favours cross scores, so the recovery by silent training is understated, not inflated").
- Evidence: Cross tests get 3 templates and matched tests 2 (Sec. 4.2.2). The direct consequence is that both reported cross-mode losses are lower bounds. The direction of the recovery fraction holds only if matched scores are kept fixed. As written, the bullet defends the paper.
- Fix: "Cross tests get 3 references against 2 (Sec. 4.2.2), so the reported cross-mode loss is a lower bound (inference)." This is shorter, and the space saved helps cover Findings 1, 3 and 9.

### 15. Low: M13 is set to not applicable in a paper about portability, and the reading count is above the limit
- Location: Table row M13. Also extra.json papers_read_in_full and verification_status.
- Evidence: Portability is the paper's second claim. The device's weight is given only as "too heavy for long sessions" (Sec. 2.2), with no mass, so M13 is not_reported (no mass given) or standard, not outside the study type. extra.json lists 10 papers read besides the target (6 prior, 4 state of the art), above the limit of 8. TaL (arxiv-2011.09804) is read only for a helmet statement, and the reused tables do not explain the excess. verification_status names the gates but not their results.
- Fix: M13 verdict not_reported with the note "helmet mass not given (Sec. 2.2)". Drop TaL if Finding 7 moves the helmet statement onto Ribeiro 2021. Record the gate results (FAIL and WARN counts) in verification_status.

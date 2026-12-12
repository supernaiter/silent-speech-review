Evaluator: a language model separate from the writer

# Evaluation: Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging (issp2011-denby-portable-ssi)

Version check: the wiki source (author-hosted ISSP 2011 PDF, pp. 89-94, sha256 68dab8fc...) is the target article itself. The HAL id halshs-00609106 resolves to this title (ISSP 2011). Body length by the gate rule: 6,916 characters (within 2,500-7,000). No banned or pipeline words before the Appendix or in the JSON values. The `short` field has no slot codes. The quotes and numbers checked against the sources are correct: 94%; "a few seconds"; "After a little practice, a 100% digit recognition rate"; 45.7 / 64.5 / 75.3 (Florescu Table 2, portable system, silent test with vocalized and silent references); 95.13% (Raugas, nine speakers, 65 words, mouthed, session-dependent); 73.8 vs 96.8 (Maier-Hein, "audible on non-audible"); 96.67-100% and 1.403-3.086 s (Wang 2014). The DOIs and the arXiv id were checked: TaL 10.1109/SLT48900.2021.9383619 = arXiv 2011.09804; ASRU 10.1109/ASRU.2005.1566521; the Interspeech DOIs match the papers' own footers.

## Findings

1. **major. The review leaves out the concurrent online test that the same group ran on the same device (Standing, M13).**
   - Text at fault: "the closest later online closed-set result is 96.67% to 100% on 60 mouthed phrases with articulography [[4]] [later]". Also the M13 state-of-the-art line, and "it reports neither a trial count nor a latency".
   - Evidence: Denby, Cai, Roussel, Dreyfus, Crevier-Buchman, Pillot-Loiseau, Hueber, Chollet, "Tests of an interactive, phrasebook-style post-laryngectomy voice-replacement system", ICPhS 2011 (August 2011, so [concurrent]). It ran an online test with the ultrasound helmet: 60 silently articulated phrases, DTW, playback. The topic table already holds its read quote "S1 57/60 95%; S2 60/60 100%; L 50/60 83%", entered for the Wang 2014 review. That review's verdict says the same live task "was run with ultrasound and lip video at 95-100% for healthy speakers (ICPhS 2011)". Wang 2014 itself (Sec. 1) cites it as the ultrasound SSI "tested online with multiple subjects". This is the nearest online closed-set result to the digit demonstrator: same group, sensor and protocol, and it has trial denominators, including a laryngectomized speaker.
   - Fix: add it as a [concurrent] reference. In the Verdict and the M13 section, name it as the group's own counted online test, run within months. Keep Wang 2014 as the [later] cross-sensor result with latency.

2. **major. The M13 Verdict claim is internally inconsistent and ignores a known prior.**
   - Text at fault: "The online digit demonstrator (M13) is the earliest online test among 28 earlier non-acoustic recognizers (Appendix), but online lip reading and an EMG-controlled browser came before it". Also "None of 28 earlier non-acoustic recognizers reports a recognizer speed or an online test ... all score recorded data offline".
   - Evidence: (a) The target cannot be "earliest among 28 earlier" recognizers. The sentence then names an earlier online system in the same clause. (b) The EMG-controlled web browser (Jorgensen and Binsted, HICSS 2005, as described by Maier-Hein et al. 2005, Sec. 2) is an EMG recognizer. It falls inside the stated population ("non-acoustic articulatory or neural signals measured on the speaker"). It was left out only because the collection has no text for it. The writer lessons say known studies are counted, marked as having no source text, not dropped. With it, the count is 1 of 29 priors, not 0 of 28. (c) In plain English, "non-acoustic recognizers" includes lip reading. Only the Appendix states that lip-video-only systems are excluded. (d) Maier-Hein says only that Jorgensen "developed a web browser interface that is controlled by myoelectric signals". The review should not call it an online test of recognition accuracy.
   - Fix: write "0 of the 28 earlier articulatory or neural recognizers with text report speed or an online test; a 29th, Jorgensen and Binsted's EMG-controlled web browser (2005, as described in [6]), was a live interface; real-time lip reading, outside this population, was also reported earlier [5]." Drop "earliest". The verdict stays standard.

3. **major. Calling the 100% result a contradiction overstates the case and takes credit for the authors' own proposal (M04, Verdict).**
   - Text at fault: "it contradicts the group's own 45.7% for the same crossed design [[2]] without a denominator". Also "after practice in which the speaker hears the matched playback and can adjust articulation to the templates. That is user adaptation, not transfer."
   - Evidence: Florescu's 45.7% is a mean over four French speakers on 50 French words, with EigenTongue PCA features and no practice. The target uses one English speaker, 10 digits, 30 DCT coefficients, and is "after a little practice". These are different conditions, so the two results do not contradict each other. Florescu et al. also propose this exact step in Sec. 6: "can a speaker 'learn' how to articulate in such a way as to further improve his recognition score. A real time implementation of the DTW may be one way of helping to attack this problem." The idea of user learning, not transfer, therefore belongs to the authors and should be credited to them. The target does not describe the practice at all. "Hears the matched playback and can adjust articulation" is an inference written as fact.
   - Fix: "Florescu et al. measured 45.7% for silent words against vocalized references before any practice and proposed testing whether speakers learn to raise it with a real-time DTW (Sec. 6); the 100% here is that learning test, on a vocabulary five times smaller<!--calc-->, with no trial count and no pre-practice score." The overreach is then the missing denominator, not a contradiction.

4. **major. The M04 state of the art is a 2005 prior.**
   - Text at fault: "**State of the art:** In 2005, on ten English digits, EMG models trained on audible speech scored 73.8% ..." The table cell "73.8% on 10 EMG digits, audible-trained [[6]]" has the same problem.
   - Evidence: The review format defines the state of the art as the best work now. The audit itself records `"timing": "prior"` for this entry. The same M04 topic table already holds later results on the target's own signal. Ribeiro et al. 2021 (arXiv 2103.00333) is speaker-dependent TaL1 ultrasound plus lip video, trained on modal speech only: 38.42% WER on silent speech against 29.59% on modal speech, on matched sentences. Beeson 2023 is multi-speaker TaL80, voiced training: 47.15% against 26.87%. Gaddy and Klein 2020 (arXiv 2010.02960) report EMG direct transfer at 88.8% WER against 3.6% with silent-target transfer.
   - Fix: make Ribeiro 2021 [later] the state of the art, because it uses the same sensors. Keep Maier-Hein 2005 as the closest prior: digits, crossed design.

5. **minor. The review misses the concurrent and later results recorded on the same helmet (Standing "today", M05).**
   - Text at fault: "the dialing set was never rescored" (as the whole "today" statement). Also "the 94% shows the helmet data are usable".
   - Evidence: Cai et al. 2011 ([9], cited here only for speed) used "a lightweight, adjustable helmet" and the same Terason t3000 machine, with one native English speaker recorded silently. It reports 84.16% word accuracy on Visual WSJ0 5k (bigram, DCT) and 86.07% on Gigaword 20k (trigram) (Tables 1 and 4). This helmet's data became the Silent Speech Challenge archive. Ji et al. 2018 ("Updating the silent speech challenge benchmark with deep learning", Speech Communication, doi:10.1016/j.specom.2018.02.002) lowered its WER from 17.4% to 6.4%. The dialing set was never rescored, but the helmet itself was. This is the nearest "today" anchor for the device, and it supports the helmet's usability with far larger vocabularies.
   - Fix: add one clause to the standing and to M05 citing [9] [concurrent] and Ji 2018 [later]. "No shared measure" for the dialing task stays.

6. **minor. The "47-word" figure is the writer's own sum.**
   - Text at fault: "a 47-word task grammar" (Verdict, standing.task, `short`, M07).
   - Evidence: The paper lists "3 dialing commands (Call, Phone, and Dial), the digits 0-9, and 34 proper names", and names may be "a first and last name combination, or ... last name alone". 47 is the writer's sum of entries. The word count is larger if "proper names" means people with two-word names. The paper gives no grammar size.
   - Fix: write "a 47-entry vocabulary (3 commands, 10 digits, 34 names)<!--calc-->" and keep the same wording in `short` and M07.

7. **minor. The standing anchors leave out their conditions.**
   - Text at fault: "64.5% for 50 isolated words with silent references on the group's earlier helmet" and "95.13% for 65 mouthed words with surface EMG over nine speakers".
   - Evidence: The 64.5% is a mean over four French speakers, with leave-one-list-out DTW. The 95.13% is session-dependent and is the best of five feature configurations (Raugas Table 1). For session-independent testing the same paper reports 38.85% (MFCC).
   - Fix: add "four French speakers" and "session-dependent".

8. **minor. The review says "no latency" but quotes one.**
   - Text at fault: "it reports neither a trial count nor a latency" (Verdict) and "Online digit test ... no trial count or latency" (M13 note in slots.json).
   - Evidence: The M13 section itself quotes "a few seconds" of processing time (Sec. 3.2), and the authors repeat it in Sec. 4.
   - Fix: "no trial count and no measured latency (only 'a few seconds')".

9. **minor. The Appendix cites the concurrent ICPhS paper without a reference.**
   - Text at fault: "[concurrent]: the group's ICPhS and Interspeech 2011 papers [[9]] report decoding speed".
   - Evidence: [9] is only the Interspeech paper. Cai et al., "A Visual Speech Recognition System for an Ultrasound-based Silent Speech Interface", ICPhS 2011 (wiki conf-icphs2011-cai-visual-speech-recognition), has no reference entry.
   - Fix: add it as a [concurrent] reference, or drop it from the sentence.

10. **minor. The M05 population is incomplete against the target's own reference list.**
    - Text at fault: "Of 8 earlier ultrasound speech decoders, 7 fixed head and probe ... all from this group".
    - Evidence: The target cites Hueber's 2009 doctoral thesis, which is a decoder on the head-and-transducer setup. It is in the M13 population (t:reconstitution...) but not among M05's 8. The group's earlier ultrasound-to-speech work (Denby and Stone, ICASSP 2004, outside the collection) is not mentioned either. The verdict does not change, because those works would only add to the head-and-transducer count.
    - Fix: count the thesis as having no source text and update the figure (7 of 9 or 8 of 9). Alternatively, state why it is excluded.

11. **minor. `short` says the helmet is untested.**
    - Text at fault: "The portable helmet is untested".
    - Evidence: The 94% is a test of the helmet's data (Sec. 3.1). What is missing is a measure of weight, battery life or movement.
    - Fix: "The helmet's weight, battery life and tolerance of movement are not measured".

12. **minor. An inference about the lighting split is stated as fact.**
    - Text at fault: "the 100-instruction test set is drawn at random from all 400, so both conditions are in training".
    - Evidence: The paper says only "One hundred instructions were chosen at random to form a test set". The review's own question 2 asks how the set was split. Also, both sessions had the window shades open, and the only difference was room lights on or off, so the lighting manipulation was mild.
    - Fix: "the test set was drawn at random, apparently from both sessions, so ...", and add that the two sessions differ only in room lighting.

13. **minor. The M04 usual-approach count has no real denominator.**
    - Text at fault: "Overt-trained decoder tested on silent data (4)" (table) and "4 earlier studies applied overt-trained decoders to silent articulation".
    - Evidence: The population is defined as transfer studies only (4 of 4). The cell therefore presents a niche design as the usual approach. Silent decoders of the period trained on the target mode, as the target's own offline test does.
    - Fix: label the cell "Crossed overt-to-silent test, 4 prior studies (EMG 3, ultrasound and lips 1)". In the text, state that the usual use-time design trains on silent data.

Count: 13 findings (4 major, 9 minor).

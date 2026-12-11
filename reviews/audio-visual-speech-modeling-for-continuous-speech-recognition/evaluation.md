Evaluator: a language model separate from the writer

# Evaluation: audio-visual-speech-modeling-for-continuous-speech-recognition (doi-10.1109-6046.865479)

Checked against: target PDF and text (wiki papers/doi-10.1109-6046.865479/source, Tables I-III read from the rendered pages), the 1998 ICSLP paper (isca-dupont98_icslp), IDIAP RR 98-02 (the ECCV 1998 "Continuous Audio-Visual Speech Recognition" report, publications.idiap.ch/attachments/reports/1998/rr98-02.pdf), Bengio, "An Asynchronous Hidden Markov Model for Audio-Visual Speech Recognition", NIPS 15 (2002), pp. 1237-1244, the M06 audit (population labels for all 11 prior studies), and Crossref for every DOI.

Confirmed correct: Table I (video 40.3% (2.8), audio 1.4% (0.5), AV MODEL 1 1.2% (0.3)); Table II PLP and J-RASTA-PLP values (12.1, 4.3, 5.1, 4.8; 4.2, 4.6, 4.5; 16.1, 18.8, 17.9; 14.9, 15.2, 15.1); 64% relative (12.1 to 4.3) and 2.0 points (3.4 to 1.4), both marked calc; Table III (A 10%, M1 3.7%); 7.6 dB estimation error; 25 + 52 states; all quotes from the target (§IV-C, §IV-E, §V, §III-A, abstract) and the 1998 values 43.9/3.4/2.6 with Gaussian mixtures; the 1998 sentence "a significant performance improvement with MODEL2 compared to MODEL1"; footnote 7 names only ref. [23] (Tomlinson et al.). Population counts reproduce from the audit labels: 11 prior recognizers; continuous or connected 7 (Duchnowski 94, Potamianos 97, André-Obrecht 97, Jourlin 97, Rogozan 97, Meier 97, Dupont 98); isolated 4 (Krone 97, Vogt 97, Matthews 96, Talle 99); out of step within a unit 4 (André-Obrecht, Jourlin, Rogozan, Dupont 98); noise-driven weight 3. All five DOIs match title, venue and year. Body before the Appendix is 6,898 characters.

## Findings

1. **major — "today" standing misses a later continuous M2VTS digit result.**
   Text: Verdict "and still stands (Appendix)"; M06 State of the art "the [concurrent] and [later] M2VTS studies use isolated digits [8], [9]"; verdict.json `standing.today` "no later continuous M2VTS digit result (later M2VTS work uses isolated digits ...)"; audit `state_of_the_art.metric` same.
   Evidence: Bengio, NIPS 15 (2002), §5, runs continuous M2VTS digit strings (37 subjects, 185 recordings, 5-fold cross-validation, the fixed digit order "not used during recognition"), using Dupont and Luettin's visual features, with an asynchronous HMM. Table 1: AV AHMM 4.8% (±3.1) at 15 dB, 11.4% at 10 dB, 22.3% at 5 dB, 41.1% at 0 dB; audio HMM 2.9% at 15 dB; video 39.6%. It reports no clean value, uses Noisex noise, and does not constrain the digit count, so it does not match the target's clean 1.2% with the digit count known in advance. But the statement that no later continuous M2VTS result exists is false. (A longer IDIAP follow-up, Bengio 2004, extends this on M2VTS.)
   Fix: in `standing.today`, the M06 State of the art line and the audit, replace the claim with: "the one later continuous M2VTS digit study [later] (Bengio, NIPS 2002, asynchronous HMM) reports no clean result and leaves the digit count free (4.8% at 15 dB Noisex noise), so 1.2% clean remains the only result in this condition". Add the reference labelled [later]. Keep "still stands", but only for the clean, known-digit-count condition.

2. **major — M06 `ahead` rests on a gain the review itself assigns to the acoustic model, with the authors' own earlier system as the only comparator.**
   Text: "The changed component, stream integration (M06), is ahead on that result"; "Verdict: ahead on result: 1.2% against 2.6% ... The credit goes to in-step weighted combination on a hybrid acoustic model, not to the learned asynchrony."
   Evidence: (a) The only prior value is the authors' own 1998 system. The ECCV 1998 / IDIAP RR 98-02 version reports the same 43.9/3.4/2.6, so it is the same experiment and no other group's result exists. "Ahead of prior work" therefore means ahead of the authors' own conference version, which shows a change between versions and says nothing about the field. (b) On clean speech, which is the headline condition, the target says adding vision "does not yield significant performance improvement" (1.4% to 1.2%, §IV-C). The review shows that the 1.4-point gain over 1998 follows audio alone (3.4 to 1.4), and the change between versions is the hybrid MLP state estimator. So stream integration contributes no significant part of the 1.2%-against-2.6% margin. Crediting it to "in-step weighted combination" contradicts the review's own analysis. (c) "Far beyond the 0.3-point standard deviation" uses only the target's spread. The 1998 paper gives no per-cut spread.
   Fix: either (i) state explicitly that M06 here covers the whole decoder including the MLP/HMM state estimator, and reword the reason to "ahead on result, carried by the hybrid MLP/HMM acoustic model (audio alone 3.4% to 1.4%); fusion adds a non-significant 0.2 points on clean speech", noting that the only comparator is the authors' own 1998 version; or (ii) move the headline credit to the noisy condition, where fusion is significant (J-RASTA-PLP 12.1% to 4.3% mean, Table II). That condition has no matched prior because the 1998 noisy results are clean-trained and only in a figure, so the verdict should then be "standard" or rest on a named first demonstration. Option (ii) is more honest about stream integration. Whichever is chosen, `short` and `standing.basis` must say the margin over 1998 comes from the acoustic model.

3. **major — the usual-approach design count labels the wrong 7 studies.**
   Text: M06 "Usual approach: of 11 earlier audio-visual recognizers (Appendix), 7 test connected or continuous strings, with concatenated features or separate audio and visual models combined in step; 4 let the streams drift out of step"; table cell "Separate streams combined in step, or concatenated features (7)"; slots.json M06 `matched: 7`, `field` "Separate streams combined in step, or concatenated features"; audit `usual_approach.pids` lists the 7 continuous-task studies.
   Evidence: the 7 continuous studies include all 4 out-of-step designs (André-Obrecht, Jourlin, Rogozan, Dupont 98). So only 3 of the 7 (Duchnowski 94, Meier 97, Potamianos 97) are purely in-step or concatenated. The sentence presents the 7 as in-step/concatenated designs, and the table count of 7 is a task count placed under a design label. By design, 7 of 11 never go out of step, but that set is different: Duchnowski, Meier, Potamianos 97, Krone, Talle, Matthews, Vogt. Krone and Talle use neural late integration after classification, not in-step decoding.
   Fix: reword to "of 11 earlier recognizers, 7 test connected or continuous strings; by design, 7 of 11 keep the streams in step or concatenate features (Krone and Talle by late integration on isolated words), 4 let them drift within a unit ...". Set the table and slots `field` and `matched` to the design count (7 of 11, with its own pid list in the audit), or change the label to the task ("Connected or continuous strings (7)").

4. **minor — "beats" overstates differences the authors call non-significant.**
   Text: Verdict "with noise-robust features the in-step MODEL 1 beats both out-of-step variants (4.3% mean WER against 5.1% and 4.8%, Table II)"; M06 "Under white noise vision does the work, in step."
   Evidence: §IV-E: "did not yield any performance gain (the results are not significantly different across the models)". The standard deviations over the cuts (0.5, 0.9, 0.8) overlap.
   Fix: "with noise-robust features the out-of-step variants are no better than in-step MODEL 1 (5.1% and 4.8% against 4.3%, not significantly different, Table II)".

5. **minor — the rebuttal of §III-A counts studies the claim is not about.**
   Text: Verdict "The claim that earlier stream-independent systems addressed isolated words does not hold: 7 of the 11 recognize connected or continuous strings"; claims section "Prior work".
   Evidence: §III-A is about systems "based on conditional independence". Potamianos 97 (one audio-visual HMM) is a feature-fusion system, and Dupont 98 is the authors' own work. Among conditional-independence systems in the population (Duchnowski, Meier, Jourlin, André-Obrecht, Rogozan, Dupont 98, Krone, Talle; 8), 6 are continuous, and 5 are other groups' work. The rebuttal still holds.
   Fix: "5 of the 7 other-group recognizers that combine separately modelled streams test connected or continuous strings" (or 6 of 8 including the authors' 1998 paper), with the calc mark.

6. **minor — the paper's own inconsistency on weight estimation is missed, and the authors' admission is not credited.**
   Text: "Oracle weights" bullet.
   Evidence: §III-B4 says "The method used for final experiments however was to automatically estimate the acoustic SNR from the test data", but the Table II caption and §IV-C say the weight was optimized on a same-noise development set. Only Table III uses the estimated SNR. The 1998 version itself stated that oracle-weight results "do not represent what could be achieved with a practical system".
   Fix: add one clause: "§III-B4 calls SNR-estimated weights the method of the final experiments, yet only Table III uses them".

7. **minor — row fields misstate the protocol.**
   Text: `<slug>.json` en.speaker "Not stated", en.session "Not stated", en.mode "Not stated".
   Evidence: §IV gives the same 37 speakers in training and test (multispeaker), with test recordings from a different session (recordings one week apart, 3 train / 1 development / 1 test per cut), offline.
   Fix: speaker "Multispeaker: same 37 speakers in training and test"; session "Test recording from a session not used in training"; mode "Offline".

8. **minor — pipeline wording in the Appendix.**
   Text: Appendix "Candidates: pattern match on the records, 368 unique studies (slot-filled 7,345)"; "Known-item recall of the keyword matches".
   Evidence: writer lessons ban "pattern match" outside the rendered matched_tier label.
   Fix: "Candidates: keyword matches in the records, 368 unique studies (7,345 studies with this component filled)".

9. **minor — the earlier-version link is incomplete.**
   Text: Reference 2 and the Appendix call the ICSLP 1998 paper "the one earlier result".
   Evidence: IDIAP RR 98-02 / ECCV 1998 (Luettin and Dupont, "Continuous Audio-Visual Speech Recognition", LNCS 1407, 657-673) reports the identical 43.9/3.4/2.6 on the same cuts.
   Fix: name it in the Appendix as a version of the same experiment, merged with [2], so readers see that no independent prior exists.

Count: 9 findings (3 major, 6 minor).

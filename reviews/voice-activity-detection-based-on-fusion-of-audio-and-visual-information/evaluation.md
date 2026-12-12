Evaluator: a language model separate from the writer

# Evaluation: Takeuchi et al., AVSP 2009 (isca-takeuchi09_avsp)

Sources checked: the paper's own text (papers/isca-takeuchi09_avsp/source/sc_text.txt), Takeuchi et al. AVSP 2010 (isca-takeuchi10_avsp), Rivet et al. AVSP 2007 (isca-rivet07b_avsp), Siatras et al. 2006 (doi-10.5281-zenodo.40178), Almajai and Milner Interspeech 2009 (isca-almajai09_interspeech), Schacht et al. 2007 (abstract), and Almajai and Milner, EUSIPCO 2008, full paper from the EURASIP Open Library (openlibrary.eurasip.org/download/?l=2008_1569105306). DOIs checked against Crossref, doi.org and Zenodo.

The numbers check out against the paper: 4.7% (Table 3, clean), 8.0% (Table 9, white 0 dB), 9.2% (Table 4), 19.4% and 20.5% at audio weight 0.0 (Table 3), 21.2% (Table 7 visual), 12.5% against 26.1% (Tables 5, 8), and the 28.5/28.5 -> 28.2 inconsistency (Table 9). Rivet 90% CSD at 5% FSD on one speaker and Siatras 97.14%/3.56% on 7 individuals also match their sources. The errors are in the prior work and in the M12 reasoning.

## Findings

1. **Major: the nearest prior is wrong, and the closest earlier audio-visual detector was left unread even though the target cites it.**
Text at fault (Verdict, `standing.prior_best`): "the nearest earlier scored detectors being visual-only: 90% correct silence detection at 5% false detection on one speaker [2] and 97.14% detection at 3.56% false alarm on 7 people [3]".
Evidence: the target's ref [4] is Almajai and Milner, EUSIPCO 2008, "Using audio-visual features for robust voice activity detection in clean and noisy speech" (Lausanne, Aug 2008, so prior). It is open in the EURASIP Open Library. It is a scored audio-visual VAD: GMM audio-only (MFCC+Δ+ΔΔ), visual-only (2-D DCT) and AV-VAD on GRID, with frame classification accuracy in clean speech and in white noise from 20 to −20 dB. It reports "For a system trained and tested on the same speaker, VAD accuracy remains above 97% at all SNRs" (Sec. 5). Trained on speakers s12 and s19 and tested on s6, its visual-only accuracy falls "from 97% to 72%" (Sec. 4.3). Same task, same noise type (white noise), same 0 dB point, and it fuses audio and video. It is far closer than two visual-only detectors on other material. The audit labels it only "from the target's own description", and the M12 tally counts it as unlabelled.
Fix: name Almajai and Milner 2008 as the nearest prior in Verdict sentence 1 and in `standing.prior_best`. Give its figures: frame accuracy above 97% in white noise down to −20 dB, speaker-dependent, one test speaker on GRID; held-out-speaker results lower. Then say why the comparison is not matched: accuracy over frames against the target's mean of FAR and FRR, a different corpus, a 25 fps video stream upsampled to 100 Hz, and one test speaker. "No shared measure" can stay. The sentence must not say the nearest scored priors are visual-only. Add the paper to References as EUSIPCO 2008, Lausanne, with the EURASIP Open Library link. Do not copy the page range from the target's citation: it gives "pp. 123–126", the same range it gives for Butko et al., so check it before using it. Mark it read.

2. **Major: the M12 "undoes" argument runs the wrong way, and part of its evidence belongs to another variant.**
Text at fault (Verdict and M12): "the fusion weights and thresholds were picked per test condition from the best results, which undoes the claim that untrained fusion wins when training and test conditions differ" and "the trained detector sees clean data only (Sec. 2.1) while the untrained one gets a weight and threshold per condition".
Evidence: the claim concerns F-w (trained) against F-w/o (untrained) (Sec. 3.3).
- F-w/o's threshold is not tuned. It is "dynamic and is the average of the feature parameters from frame 1 to the current frame" (Sec. 3.2.2).
- The sentence "determined empirically given the best value of previous experiments" is in Sec. 3.2.4 and describes D-w/o, not F-w/o.
- F-w/o's audio weight is 0.9 in four of five conditions and changes only for music 0 dB, to 0.5 (Table 4).
- The detector that gets a per-condition weight is the trained F-w, from 0.9 down to 0.0 (Table 3), as the review itself says.
So per-condition tuning favours the trained model, and it cannot explain why the untrained one wins under mismatch. The mismatch claim is weak for other reasons. The two variants use different features: F-w uses MFCC or power plus 4-D flow, while F-w/o uses power plus flow variance (Secs. 2.1, 2.2). The margin is also mixed: F-w/o wins at white 0 dB (9.2 against 19.4) and music 10 dB (8.0 against 8.4), and loses at white 10 dB (6.8 against 6.4).
Fix: drop the "undoes" wording and the "per-condition" claim about F-w/o. If M12 still meets the bar for its own section, base it on the tuning on test conditions. That tuning makes every reported number optimistic and favours F-w, so rank-ordering claims need held-out tuning. Otherwise demote the M12 point to "claims outrun". Put the feature confound in its place as the reason the mismatch claim is not established. Name Almajai and Milner 2008 as the earlier work that learned its SNR-dependent weight "using training data" (Sec. 3.3 of that paper). That is the protocol the target lacks.

3. **Major: the M12 held-out-speaker and evaluation tallies leave out a prior that the target cites and that is available.**
Text at fault (M12): "The paper scores frames and holds speakers out for its trained models (Sec. 3.2.1), which neither label-scored prior does". Appendix: "held-out speakers, 0 of 4 (confirmed)"; "4 have a stated evaluation; the 6 outside the collection ... are unlabelled".
Evidence: Almajai and Milner 2008 scores frames against reference labels and tests an unseen speaker (Sec. 4.3). With it, label-scored priors are 3 of 5 and held-out speakers 1 of 5. The rules require the target's own reference list to be checked for priors. This one could be obtained.
Fix: add it to the M12 tally, update the counts, and say the paper's speaker-held-out protocol has one earlier precedent. Consider also reading Asano et al. 2004 (open access, EURASIP JASP 2004(11)) and labelling its evaluation.

4. **Major: the M06 "standard" verdict rests on a reason the review's own count contradicts.**
Text at fault: "fusion was a usual design among 11 earlier ... detectors (Appendix)" and "Standard: fusion was already a usual design". The table gives "Of 11 prior: visual-only detector (5)", and the note gives "Audio-visual fusion in 3 of 11 prior".
Evidence: 3 of 11 is not the usual design. The usual design is visual-only, 5 of 11. None of the three fusion priors was read: Schacht 2007 is an abstract only, and Asano 2004 and Almajai 2008 come from descriptions. The audit admits that "whether any of the 3 earlier fusion detectors compares feature and decision fusion is not established".
Fix: base "standard" on read evidence. Almajai and Milner 2008 already combined audio and visual GMM streams with an SNR-dependent weight and compared them with audio-only, visual-only and an unweighted combination. The target's per-condition audio weight is the same idea. The four-way feature/decision × trained/untrained comparison is new as a design. However, its variants differ in features (finding 2), and its ranking changes with condition, so it is a first demonstration that does not settle anything. State "standard" on that basis and say what is new. Reword "usual design" to "an established design (3 of 11, plus ...)".

5. **Minor: the prior population misses at least two in-window detectors.**
Evidence:
- Sodoyer et al., "A study of lip movements during spontaneous dialog and its application to voice activity detection", JASA 125(2):1184–1196, Feb 2009, doi:10.1121/1.3050257. Visual-only VAD, before the 2009-03 cut-off, from the group of Rivet et al. 2007.
- de Cuetos, Neti and Senior, "Audio-visual intent-to-speak detection for human-computer interaction", ICASSP 2000, pp. 2373–2376, doi:10.1109/ICASSP.2000.859318. Fuses visual speech activity with audio energy. It is a predecessor of Iyengar and Neti 2001 but a separate design.
Neither is in the 11. Adding them gives visual-only 6 of 13 and audio-visual fusion 4 of 13. The verdict does not change.
Fix: add both with decisions, and update the denominators in the slots, the table and the Appendix. Liu and Wang 2004 and the Rivet/Aubrey 2007 visual-only work are already covered, assuming Aubrey et al. EUSIPCO 2007 is merged as a version of Rivet et al. AVSP 2007. Say so in the Appendix.

6. **Minor: the later same-group result is mislabelled as a "baseline".**
Text at fault: "reports 0.4% false acceptance and 14.0% false rejection in clean speech for its baseline" (Verdict, `standing.today`). Also: "gives a clean-speech baseline mean of 7.2%".
Evidence: in Takeuchi et al. 2010, (0.4, 14.0) is "The original (i.e. n = 1) result" of the proposed AdaBoost decision fusion without context frames (Sec. 3.3). It is not a baseline. Its best clean settings are only about 7.0% mean, e.g. (1.8, 12.1) <!--calc-->. That still sits above this paper's 4.7%, so the conclusion stands.
Fix: write "its AdaBoost fusion without context frames (n = 1)". Optionally add that no setting in Table 4 of the 2010 paper goes below about 7%.

7. **Minor: one claim about the paper's tables is only partly true.**
Text at fault: "Table 9 is OR, at 6.9% to 28.2%, below AND in Table 8 (26.1% to 27.1%)".
Evidence: at music 0 dB, OR is 28.2% and AND is 27.1%, so OR is not below AND there.
Fix: "below AND in four of five conditions".

8. **Minor: length and JSON process note.**
Evidence: the text before the Appendix is 7,363 characters raw, or about 7,150 without link targets. That is over the 7,000 cap. `verification_status.open_items` in the JSON says "Design labels for the six priors outside the collection come from the target's own description ... and from descriptions in ...". That is a process note, and it uses "outside the collection".
Fix: trim the body. The two Siatras sentences in M06 and part of the Usual-approach listing can be shortened. Remove or rewrite open_items once finding 1 is applied.

9. **Minor: "What the field needs next" leaves out the existing precedent.**
Text at fault: "M12: choose weights and thresholds on held-out speakers, or report ROC curves per condition [2]".
Evidence: Almajai and Milner 2008 already learned the audio weight per SNR on training data.
Fix: cite it alongside [2].

Citations: the DOIs for Siatras (Zenodo 40178), Lee 2007 (Interspeech.2007-298, pp. 718–721), Asano 2004 (S1110865704402303, issue 11) and Sharma 2019 (Interspeech.2019-3253, pp. 2000–2004) match their titles. Venues and years are correct. The labels (prior/[later]) are correct.

Count: 9 findings (4 major, 5 minor).

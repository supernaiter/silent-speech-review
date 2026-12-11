Evaluator: a language model separate from the writer

Evaluation of the review of Ishi, Sato, Hagita, Lao, "Real-time audio-visual voice activity detection for speech recognition in noisy environments", AVSP 2010 (wiki pid isca-ishi10_avsp). Date: 2026-12-11.

Checked against: the target text in the wiki folder (`papers/isca-ishi10_avsp/source/sc_text.txt`, AVSP 2010 archive version, the article itself); Lee et al. 2007, Takeuchi et al. 2009, Rivet et al. 2007, Tamura et al. 2010 and Sharma et al. 2019 at the cited passages; the two audits; Crossref and DataCite for every DOI. Gate run: check_review.py reports 0 FAIL, 1 WARN (read budget, from earlier reviews' reads in the reused topic tables), body 6,960 characters.

Confirmed correct: all target numbers (around 90% / 82% at 50 dBA, around 75% for both at 65 dBA, threshold 0.004, about 26 fps, about 700 ms visual latency, 1 m, 4 subjects, 66 keywords and 20 sentences, about 1000-keyword grammar); Lee et al. 95% and 99.3% (Sec. 5, abstract); Takeuchi et al. leave-one-speaker-out over 11 speakers and the Table 3 averages 4.7 / 19.4 / 20.5; Rivet et al. "CSD of 90% for a FSD of 5%"; Tamura et al. "19.6% and 10.8% improvements are expected using the manual VAD labels"; Sharma et al. 92.2% speaker-independent frame accuracy, 27/3/2 speaker split (Table 1, Sec. 4.1.1). Chronology labels are right (Takeuchi 2009-09 prior; Tamura 2010-09 concurrent; Sharma 2019-09 later). All four DOIs match their titles, authors, years and pages (Lee 718-721; Sharma 2000-2004; Tamura Interspeech.2010-714; Siatras zenodo.40178, EUSIPCO 2006). The `<!--calc-->` value "about 9% relative" (8/90 = 8.9%) is correct.

## Findings

1. **major. The "today" part of the standing names a result on a different measure, and calls it "the best".**
   Text at fault: Verdict sentence 1, "today the best visual detector reaches 92.2% frame accuracy on held-out GRID speakers [3] [later], a measure this paper does not report (Sec. 3.2)"; `verdict.json` `standing.today`: "no later result on this measure; best visual detector 92.2% frame accuracy on GRID with held-out speakers [@sharma2019realtime]"; M06 **State of the art:** "The best visual detector (2019) ... reaches 92.2% ... the gap is open, then and now"; the same 92.2% in the M12 **State of the art:** line.
   Evidence: The standing compares keyword accuracy of a live recogniser behind an audio-only versus audio-visual detector (`standing.task`). Sharma et al. report frame and end-point accuracy of a visual-only detector on GRID (and Indian-English, VidTIMIT), with no recogniser behind it (Table 1-3). The review's own `basis` says no later study reports this measure, so `today` should be empty, as the table cells already are ("–"). "Best" is also not established: the later population was only screened by date (44 "later" decisions), not ranked, and later detectors in the collection report other datasets and metrics (Tao and Busso 2017/2018, F1 on their own corpus; isca-tao17_avvad, isca-tao18_avsad), so 92.2% is the best only of one GRID speaker-independent split. "The gap is open, then and now" carries no comparison.
   Fix: set `standing.today` to null ("no later result on this measure"). In the Verdict replace the clause with "no later study reports keyword accuracy behind a visual gate either; later visual detectors are scored frame by frame, for example 92.2% on two held-out GRID speakers [3] [later]". In the M06 and M12 **State of the art:** lines drop "best" and "the gap is open, then and now"; say "No later work reports this measure; later visual detectors are scored against frame labels, e.g. Sharma et al. 92.2% frame accuracy on 2 held-out GRID speakers [3] [later]". Keep the table cells "–".

2. **minor. The 50 dBA comparison in the standing sentence does not say which detector is better.**
   Text at fault: Verdict sentence 1, "and around 82% against 90% at 50 dBA"; `position` and `expert_take_long` (same text).
   Evidence: Sec. 3.2: "keyword accuracies around 90% were achieved for audio-only VAD (A-VAD), while accuracies around 82% were achieved for audio-visual VAD (AV-VAD)". The sentence reads as the system's own score against an unnamed 90%; it never says that adding vision lowered accuracy, the paper's one clear result. (`short` and the M06 section do say it.)
   Fix: "... and around 82% against 90% for the audio-only detector at 50 dBA, 8 points worse [1]".

3. **minor. The abstract and conclusion leave out the 50 dBA loss; the review does not say so.**
   Text at fault: "Where the claims outrun the evidence", bullet 1, which addresses only the 65 dBA wording.
   Evidence: The abstract says "Speech recognition performance of the audio-visual VAD is shown to be comparable with audio-only VAD, for a shopping mall background noise"; Sec. 4 repeats this. Neither mentions that in the 50 dBA office condition the audio-visual detector was about 8 points worse (Sec. 3.2). This is the paper's clearest overreach: a reader of the abstract would not learn that vision hurt in quiet conditions.
   Fix: add to bullet 1: "The abstract and Sec. 4 report only the mall condition ('comparable with audio-only VAD'); the 8-point loss at 50 dBA (Sec. 3.2) appears in neither." To stay under the length cap, shorten the M06 paragraph (see 8).

4. **minor. M12 names two conclusions it undoes, but detector scoring would undo only one; the other the authors already withdraw.**
   Text at fault: Verdict, "That gap undoes the paper's two readings of its figure (Sec. 3.2), that the 50 dBA loss comes from utterances with little lip motion and that the audio-visual detector does better at 65 dBA"; M12 section, "and 'better results are observed for AV-VAD' (Sec. 3.2) on two averages both around 75% from four speakers".
   Evidence: Scoring the detector against hand-marked intervals tests the first reading (missed utterances). The second is contradicted by the paper's own numbers ("around 75% ... for both", Sec. 3.2), which needs no labels, and the authors withdraw it themselves in Sec. 4 ("the present evaluation data did not show clear improvements of using AV-VAD"). Presenting it as what the review's M12 gap undoes makes an authors' caveat into a review finding (rules: credit caveats to the authors). The `behind` verdict itself is sound: 4 of 7 earlier labelled evaluations score against labels, 3 of them read (Siatras, Rivet, Takeuchi) and the best, Takeuchi et al., named; and the first reading is a conclusion that label scoring would undo.
   Fix: Verdict: "That gap undoes the paper's explanation of the 50 dBA loss, that it comes from utterances with little lip motion (Sec. 3.2), which rests on no count of missed utterances. Its 65 dBA reading, 'better results are observed for AV-VAD', is contradicted by its own 'around 75% ... for both', as the authors concede in Sec. 4." Make the same split in the M12 section.

5. **minor. The M12 denominator leaves out three detectors the target cites, at least one of which is known to score against frame labels.**
   Text at fault: Appendix M12, "Of the 11 prior studies, 7 have a labelled evaluation (the 3 outside the collection and one known from its abstract only are unlabelled)"; M12 **Usual approach:** "Four of seven".
   Evidence: The rules require every decoder the target cites to be in the population. Almajai and Milner 2008 (target ref. [7]) report frame-level detector accuracy against labels: Sharma et al. 2019 Table 1 reproduces "DCT2008 [18] 97.66 ... 74.68" as speaker-dependent and independent frame accuracy for it. Sodoyer et al. 2006 (target ref. [6]) is an ROC-type speech/non-speech analysis by the Rivet group. Labelling them would give at least 5 of 8 and probably 6 or 7 of 10 scored against labels, which makes `behind` stronger, not weaker.
   Fix: label Almajai and Milner 2008 from Sharma et al.'s Table 1 or its abstract (scored against labels), and Liu and Wang 2004 and Sodoyer et al. 2006 from their abstracts; update the count, or say in the Appendix that the three are left out of the denominator and why.

6. **minor. Earlier live visual gates outside the collection are missed, so "one earlier live gate" is too low.**
   Text at fault: table, M13 "Usual approach": "Offline; one earlier live gate"; slots M13 note "Lee et al. 2007 also live"; M06 "1, Lee et al., lets a lip-movement check decide whether a running recogniser's detector passes audio on".
   Evidence: Iyengar and Neti, "A vision-based microphone switch for speech intent detection", IEEE ICCV Workshop RATFG-RTS 2001, doi:10.1109/RATFG.2001.938917, is a real-time visual switch that opens the microphone for a recogniser. Libal, Connell, Potamianos and Marcheret, "An embedded system for in-vehicle visual speech activity detection", IEEE MMSP 2007, doi:10.1109/MMSP.2007.4412866, is a real-time embedded visual speech activity detector. Both are earlier than the target by more than 6 months. Neither changes a verdict (M06 standard, M13 standard become firmer), but the counts are collection-bound and the M13 cell reads as a field fact.
   Fix: M13 cell "Mostly offline; earlier live gates [2] and others"; add one Appendix line naming the two as earlier live visual gates outside the collection, excluded from the counts. Do not cite them as missed by the target unless you check its scope (they are prior, so citing them is allowed).

7. **minor. Appendix tier "confirmed" covers labels that the open items say rest on index entries.**
   Text at fault: Appendix M06, "Usual design among the 8 labelled (confirmed)"; M12, "scored against reference labels, 4 of 7 (confirmed)"; `verification_status.open_items`: "Design labels for Almajai and Milner 2009 (AVSP) and Rivet et al. 2007 (separation) rest on their index entries".
   Evidence: Almajai and Milner 2009 (AVSP) is one of the 4 fusion detectors (M06) and one of the 4 scored against labels (M12). The `behind` rule still holds on the 3 read priors, but "confirmed" overstates the tier for 2 of 8 labels.
   Fix: read the two passages and keep "confirmed", or write "6 of 8 confirmed at the source, 2 from their indexed descriptions" in the Appendix.

8. **minor. Unsupported superlative.**
   Text at fault: M06, "Its fixed threshold of 0.004 is the simplest decision of its time".
   Evidence: The Appendix gives 2 of 8 earlier detectors with a thresholded visual mouth measure (Siatras et al., Rivet et al.); no count supports "simplest". Rivet et al. also evaluated their threshold method on a single speaker, which the sentence omits.
   Fix: "Its fixed threshold of 0.004 follows the thresholded mouth measures of 2 of 8 earlier detectors (Appendix); Rivet et al. ... [5]." This also saves characters for finding 3.

9. **minor. "Speech-like noise ... not tested" overstates; the mall background is not characterised.**
   Text at fault: Verdict, "expect the gain in speech-like noise (Sec. 4), the motivating condition (Sec. 1), which is not tested"; claims bullet 2, "the test uses office noise and a played mall background".
   Evidence: A played shopping-mall background usually contains babble; the paper does not describe its content (Sec. 3.1). What is clearly untested is the failure the authors name for the audio detector, "other speech-like noises close to the microphone" (Sec. 2), i.e. a competing talker near the microphone, and the insertion reduction Sec. 4 promises.
   Fix: "... expect the gain where speech-like noise is close to the microphone (Secs. 2, 4); no competing talker was tested, and the mall recording is not characterised (Sec. 3.1)."

10. **minor. The values are not read from the figure.**
    Text at fault: M12, "with 'around' values read from Fig. 7".
    Evidence: The "around 90%", "around 82%" and "around 75%" values are stated in the Sec. 3.2 text; Fig. 7 gives the per-speaker bars, and the paper prints no exact numbers.
    Fix: "with only the rounded 'around' values of Sec. 3.2 and per-speaker bars in Fig. 7".

11. **minor. Process notes in the JSON.**
    Text at fault: `<slug>.json` and `extra.json` `verification_status.reading`: "Target read in full ... Lee et al. 2007 read in full; Takeuchi et al. 2009 at the experiments and Table 3 ..."; `open_items`: "... rest on their index entries".
    Evidence: writer_lessons: "No process notes anywhere, including JSON fields"; none of the 398 published rows on origin/main has a `reading` field.
    Fix: drop `reading`; reword `open_items` without "index entries" (e.g. "Design labels for Almajai and Milner 2009 and Rivet et al. 2007 (separation) are taken from their abstracts"), or settle them (finding 7) and remove the item.

Not raised: the M06 `standard` verdict (Lee et al. 2007, read, has the same live lip-movement gate and is not cited by the target, refs. [5]-[9]); the [concurrent] label on Tamura et al.; English, pipeline words and slot codes before the Appendix and in `short` (none found); body length (6,960, within the limit; findings 3 and 9 add text, finding 8 and the shorter state-of-the-art lines in finding 1 should offset it).

Count: 11 findings (1 major, 10 minor).

Evaluator: a language model separate from the writer

Review: lipreading-with-long-short-term-memory (wiki pid arxiv-1601.08188), rewrite of the version on origin/main of silent-speech-review. Date: 2026-12-12.
Sources checked: target arXiv v1 text (sha256 of PDF dd6a2694…, matches the review's fixed version); Chung et al. arXiv-1611.05358 Sec. 5.3-5.4 and Table 8; Wand, Vu, Schmidhuber arXiv-1804.11127 Sec. 3, Tables 1 and 3; Abdelaziz and Kolossa 2014 Sec. 5 and Table 1; Duchnowski et al. 1994; the M06 audit (slug-suffixed keys), notes.json, slots.json, <slug>.json, verdict.json, linkedin.txt; the published review.md; DOIs resolved at doi.org and Crossref.

## Findings

1. **major — "the paper's split" for Chung et al. 3.0% WER is not supported.**
   Text at fault (Verdict, `standing.today`, `position`): "sentence decoding on the paper's split reaches 3.0% WER after pre-training on another corpus [4]"; M06 State of the art: "3.0% sentence WER on the paper's split in 2016"; Where the claims outrun: "beside sentence-level WERs on the same split"; reference 4 note "sentence-level results on the target's GRID split"; audit `state_of_the_art_…` metric "on the target's per-speaker split (255 test utterances per speaker)"; linkedin.txt "sentence-level decoding on the paper's split".
   Evidence: Chung et al. Sec. 5.4 say only that "The evaluation follows the standard protocol of [39] and [2] – the data is randomly divided into train, validation and test sets, where the latter contains 255 utterances for each speaker." [39] is the target and [2] is LipNet, whose two protocols differ. The target's test set is 255 word clips per speaker (51 words × 5, Sec. 3) on speakers 1–19 with 6000 word clips per speaker for training; 255 test *sentences* per speaker is LipNet's overlapped-speaker split. Chung et al. name no speakers. So the split is Chung's own description of two different protocols; it matches LipNet in test unit, not the target, and the speaker set is unknown.
   Fix: "3.0% sentence WER on GRID with 255 test sentences per speaker, a random split that Chung et al. describe as the protocol of this paper and of LipNet (speakers not stated), after pre-training on LRS [4]". Apply the same wording in verdict.json `standing.today`, `position`, the State of the art paragraph, the cross-task bullet, the refs note, the audit metric (slug-suffixed key only) and linkedin.txt. The published version's quote "the standard protocol" is closer and should come back in place of "the paper's split".

2. **major — The HMM count disagrees across text, table, slots and JSON, and "over hand-crafted features" is wrong for 2 of the 84.**
   Text at fault: Verdict "84 of them are HMMs over hand-crafted features"; M06 "84 decode with HMM-family models over hand-crafted or shape features"; Appendix "Usual design: HMM-family decoder over hand-crafted or shape features, 84 of 120"; table "HMM-family decoder on hand-crafted features (83)"; slots.json M06 `n: 117, matched: 83`; <slug>.json topics: population 119, in_collection 112, hmm_family_decoder 83, network_learns_from_mouth_pixels 4.
   Evidence: the audit `studies_lipreading-with-long-short-term-memory` has 120 studies; 84 are HMM-family, of which 82 have hand-crafted or shape features and 2 (Noda et al. 2014 [11], Noda et al. 2015 [13]) have CNN features learned from mouth pixels. The design_counts key gives 120/113/84/5. The table, slots.json and <slug>.json carry an older 117/119/83 state.
   Fix: either "84 of 120 decode with an HMM-family model, 82 of them over hand-crafted or shape features" or set the usual approach to "HMM-family decoder" with 84. Regenerate slots.json (n=120, matched=84 or 82 to match the chosen wording), the table cell, and <slug>.json `design_counts`/`usual_approach` from the audit.

3. **major — The absence statement "none of the 120 … trains a recurrent decoder jointly with a pixel front end" contains an unresolved study.**
   Text at fault: Verdict and M06 "none of 120 earlier lip-reading decoders trains a recurrent decoder jointly with a pixel front end"; Appendix "Recurrent decoder trained jointly with a pixel front end: 0 of 120".
   Evidence: the audit labels Tsunekawa et al. 2004 [8] front end "not stated in the abstract", and <slug>.json `verification_status.open_items` says "the Tsunekawa abstract does not give the visual front end". A recurrent neural prediction model per word could take downsampled lip images directly; the abstract cannot exclude it. The counterexample hunt otherwise holds: Rabi and Lu 1998 use image-processing features; Duchnowski et al. 1994 and Meier et al. 1997 (MS-TDNN, pixel input, joint training) are time-delay, not recurrent; Noda et al. 2014/2015 and Ngiam et al. 2011 train pixel features separately; Movellan and Mineiro 1999 use lip-contour PCA; Petridis and Pantic is [concurrent] and trains its LSTM separately; Garg et al. 2016 and LipNet (arXiv 2016-11) are [later]. No gated recurrent lip reader before 2015-07 was found. So `ahead, by design` stands on the gated (LSTM) decoder trained jointly with the pixel layer, which holds for all 120 including Tsunekawa (an RNPM is not gated).
   Fix: "none of 119 earlier decoders with a stated front end trains a recurrent decoder jointly with a pixel front end (the front end of [8] is not given in its abstract), and none of the 120 uses a gated recurrent network (Appendix)". Same change in the Appendix ("0 of 119; 1 front end not stated") and verdict.json `position`.

4. **minor — "level with an HMM" for Tsunekawa et al. has no supporting quote.**
   Text at fault: "score 8 words from 5 persons with recurrent neural prediction models, level with an HMM [8]".
   Evidence: notes entry r3 quote is only "The effectiveness of the proposed method is confirmed by using 8 words captured from 5 persons."; the HMM comparison sits in the note text, not in the quote. The abstract could not be retrieved independently (publisher elides it).
   Fix: drop "level with an HMM" or add the abstract sentence that states the HMM comparison to notes.json.

5. **minor — The later same-protocol figure omits the held-out-speaker number.**
   Text at fault: Verdict "today the same word protocol reaches 84.7% on development speakers 1–20 [3]"; `short` "the same group later reached 84.7%"; linkedin.txt "the same group later reached 84.7% under the same word protocol".
   Evidence: Wand et al. 2018 Table 3 ("Accuracies on the evaluation speakers", speakers #22–#34) give video only, no noise, single-noise training: 83.0% ± 4.5%; 84.7% ± 3.6% is Table 1, development speakers #1–#20, which include the target's evaluation speakers 10–19 used there as development speakers. The 83.0% figure is the closer analogue of the target's held-out-from-tuning evaluation speakers.
   Fix: "84.7% on development speakers 1–20 and 83.0% on evaluation speakers 22–34 [3]"; in `short`: "the same group later reached 83–85% on other GRID speakers".

6. **minor — The JSON open item about Abdelaziz and Kolossa is wrong.**
   Text at fault: <slug>.json `verification_status.open_items`: "Abdelaziz and Kolossa 2014 do not state whether their GRID models are speaker-dependent."
   Evidence: Abdelaziz and Kolossa 2014 Sec. 5: "The single-modality word HMMs are speaker-dependent, linear models."
   Fix: delete the sentence; optionally add "speaker-dependent word HMMs" to the Missing-HMM-baseline bullet, which strengthens the comparison (both sides are speaker-dependent; task and split differ).

7. **minor — Lost from the published version: the paper states how standardization was done, and the new question asks it anyway.**
   Text at fault: Questions "Were standardization statistics computed on training clips only?"
   Evidence: target Sec. 3: "all the values in the complete dataset were standardized". The published version reported this as a small leak of pooled statistics into test clips, contrasted with Duchnowski et al. fitting PCA and LDA on training data only.
   Fix: drop the question and restore a bullet under "Where the claims outrun the evidence": "Standardization over 'the complete dataset' (Sec. 3) shares pooled statistics with test clips, a small leak<!--calc-->."

8. **minor — Lost from the published version: other correct points.**
   (a) "The experiments, not described in this paper, also included the highly popular CNNs … but the results did not improve" (Sec. 6) is an untested claim; the published bullet "CNN layers … rests on unreported experiments" is gone. (b) The published review noted that the MS-TDNN of Duchnowski et al. is missing from the target's reference list and that "Manual feature extraction is no longer required" (Sec. 1) restates a 1994 capability; the new text cites [5] but no longer says the target omits it (only <slug>.json `limitations` says "uncited"). (c) The test-set size (five clips per word, 255 per speaker, Sec. 3) and "no seeds" are no longer stated; the size matters for finding 1.
   Fix: restore (a) as a bullet, (b) as one clause in the M06 paragraph ("[5], which the paper does not cite"), and (c) in the M12 table cell or the Speakers bullet.

9. **minor — "time handled by delays and DTW" omits that the 1994 system was audio-visual on one speaker's spelled letters.**
   Text at fault: "the MS-TDNN, trained by back-propagation on 384 gray-level pixel values per frame, with time handled by delays and DTW [5]".
   Evidence: published version and Duchnowski et al. text (384-dimensional normalized pixel vectors, connected letters, audio-visual integration). The comparison with a 51-word, 19-speaker visual-only task is clearer with the condition.
   Fix: add "on one speaker's spelled letters, within an audio-visual system".

## Points asked to check

- (1) M06 ahead by design: holds on the gated recurrent decoder trained jointly with the pixel layer; no earlier pixel-input joint recurrent lip reader was found (Petridis and Pantic [concurrent], separate training; Noda 2014/2015 CNN + HMM, separate; Rabi 1998, image-processing features; Tsunekawa 2004, front end unknown; Garg 2016 and LipNet [later]). Wording fix in finding 3.
- (2) Standing: 79.6% (evaluation speakers 10–19), Abdelaziz 2014 84.76% video-only (speaker-dependent word HMMs, sentence decoding, 90/5/5 split) correctly called not comparable; Wand 2018 84.7% is development speakers (finding 5); the Chung "paper's split" claim is not supported (finding 1). Chung et al. is arXiv 2016-11, CVPR 2017, correctly [later].
- (3) Ngiam DOI removal is correct: 10.5555/3104482.3104569 returns 404 at doi.org (ACM-internal prefix, not registered); the replacement PDF URL returns 200. All other DOIs match their titles, years and pages (Crossref/doi.org), including Rabi and Lu 10.1117/1.482627 and Thangthai and Harvey 10.21437/Interspeech.2017-106.
- (4) linkedin.txt ends with https://nao-ki-mura.com/r/linkedin/reviews/lipreading-with-long-short-term-memory (redirects and resolves, 200) and matches the review, but carries the errors of findings 1 and 5.

Format: English only; body before the Appendix 6,739 characters including the table; no banned or pipeline words before the Appendix; `short` has no slot codes; no M12 section; state-of-the-art cells are "–".

Count: 9 findings (3 major, 6 minor).

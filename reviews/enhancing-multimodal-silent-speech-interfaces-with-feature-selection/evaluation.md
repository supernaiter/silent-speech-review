# Evaluator: a language model separate from the writer

Date: 2026-12-09
Target: Freitas, Ferreira, Figueiredo, Teixeira, Dias, "Enhancing Multimodal Silent Speech Interfaces with Feature Selection", Interspeech 2014, 1169-1173, doi:10.21437/Interspeech.2014-297.
Checked against: the target text (ISCA PDF copy, sha256 8fb0e714...), the source texts of refs [3], [4], [6], [8], [9], [10] and [5], the texts of Raugas 2010, Meltzner 2008 and Wagner 2022, Crossref records for every DOI in the reference list, the M06 audit, slots.json, verdict.json, extra.json, row.json, plan.json and claims.md.

Totals: 3 high, 6 medium, 7 low.

---

## High

### H1. The standing names weaker, less comparable priors and leaves out the best silent isolated-word results already in the review's own population
- Location: Verdict, sentence 1; `verdict.json` and `extra.json` `standing.prior_best`; `short`.
- Evidence: the review's M06 population counts Raugas et al., Interspeech 2010 (doi:10.21437/Interspeech.2010-382, collection id isca-raugas10-subvocal) as a prior under "projection". Raugas reports "a mean accuracy of 95.13% over a set of nine speakers on a 65 word closed vocabulary task" (Abstract), "limited to data in the mouthed condition" (Sec. 1), with speaker- and session-dependent models trained on 4 instances per word. That is 4.87% error on 65 silent words, against the target's 34.3% on 10 digits. The training data per class per speaker is similar: about 5 utterances per digit per speaker in the target (160 training utterances per fold, 10 classes, 3 speakers, Sec. 3.4) against 4 per word in Raugas. On the same 65-word mouthed corpus, Meltzner et al. 2008 (isca-meltzner08-subvocal) report 86.7% mouthed (Abstract), and Sridhar et al. 2010 [8] report 80.6% mouthed (Abstract and Table 2, "results are shown only for mouthed condition"). The review cites [8] only as a selection prior and never as a standing comparator. The published review of Meltzner 2008 already uses Raugas 95.13% as the state of the art on that corpus, so leaving it out here also makes the two reviews inconsistent. Same-group prior: the group's own EMG paper [10] reports 22.50% average WER on 8 European Portuguese words from one speaker ("we find the best result for K = 8 having an average WER of 22.50%", Sec. 4), well below the target's EMG-only 45.0-46.7%.
- Fix: keep `at_publication: below the best`, but rest it on Raugas 2010 (95.13%, 65 mouthed words, 9 speakers, sEMG, PCA then SVM, speaker- and session-dependent), with Meltzner 2008 at 86.7% as support. Name the conditions: silent versus unstated mode, per-speaker models versus pooled speakers, 65 versus 10 classes. Add Raugas to the reference list as a prior (it is already counted in the 23). Move Florescu and Chan to supporting roles, or drop them; see H2 and H3.

### H2. The Florescu comparison reads as the opposite of what the numbers show
- Location: Verdict, sentence 1 ("stood below earlier systems: ultrasound plus lip video had reached 65.3% accuracy on 50 silently articulated French words [3]"); `short` ("below earlier ultrasound-plus-lip ... systems").
- Evidence: the target's 34.3% error is 65.7% accuracy<!--calc-->, which is numerically above Florescu's 65.3% (fixed system; 64.5% portable; Table 2 of [3]). The review's own `standing.basis` says the target "matches the error" of that system. "Below" holds only after taking the vocabulary into account: 50 against 10 classes, chance 2% against 10%. Florescu's models are also per speaker (the DTW references come from the same speaker's other repetitions, Sec. 4.2.2), trained on 2 repetitions per word. As written, the reader sees a higher number described as "below".
- Fix: if Florescu stays, state it plainly: "about the same error as an ultrasound-plus-lip DTW system on 50 silent French words (34.7%), a vocabulary five times larger". Also mark the arithmetic with `<!--calc-->`. Better, make Raugas (H1) the comparator that carries "below", and drop "ultrasound-plus-lip" from `short`.

### H3. Chan 2001's 2.68% and 10.36% are not a like-for-like digit result
- Location: Verdict, sentence 1; `standing.prior_best`; Usual approach line ("PCA then LDA on EMG digits [4]").
- Evidence: in [4], 2.68% and 10.36% are the errors of the earlier LDA classifier for subjects S2 and S1 separately. They are not pooled, and they are not the paper's HMM: "the LDA classifier has classification errors of 10.36% (S1) and 2.68% (S2), while the HMM classifier has classification errors of 13.06% (S1) and 14.73% (S2)" (Sec. III). Test words were "segmented into records of 1024 ms, using the acoustic channel as a trigger" (Sec. II), so these numbers depend on audio-aligned segmentation. Your own inclusion rule excludes systems that use the acoustic signal at test, and this is close to that boundary. The same paper shows that the LDA error rises to 55.41% (S1) and 44.64% (S2) with ±100 ms of misalignment (Sec. III), which brackets the target's EMG-only 45.0-46.7%. Each Chan subject also had about 225 training words (15 series of 30, split in half; Sec. II), against roughly 53 per speaker in the target.
- Fix: drop Chan as a standing comparator. If it stays, give its conditions: spoken aloud, segmentation triggered by the audio onset, per-subject LDA, 2 subjects, HMM 13.06-14.73%. The misalignment result is better used as a confound: a low EMG digit error needs alignment that a silent interface does not have.

---

## Medium

### M1. The "today" anchor and the M06 state-of-the-art line rest on a weak, non-comparable study
- Location: Verdict, sentence 1; M06 **State of the art** line; table M06 row; `standing.today`; audit `state_of_the_art`.
- Evidence: Kang & Moon 2025 [5] classify 8 silently mouthed letters, with 100 trials per letter and a random "60% for training, 20% for validation, and 20% for testing" split, plus data augmentation (Sec. 4). Their limitations call for "more letters, users" (Sec. 5), which indicates one wearer. The review does not give these conditions in the Verdict or the State of the art line. On this basis, "The best result no longer rests on choosing hand-crafted features" rests on a single 8-class, random-split comparison of 91.25% against 95.63%. The collection has a better-documented later silent isolated-word result: Wagner, Schaffer, Amini Digehsara, Bärhold, Plettemeier, Birkholz, "Silent speech command word recognition using stepped frequency continuous wave radar", Sci. Rep. 12:4192, 2022, doi:10.1038/s41598-022-07842-9 (collection ids doi-10.1038-s41598-022-07842-9 / pmc-8913675-sfcw-radar). It reports "recognition accuracies of 99.17% and 88.87% for the speaker-dependent multi-session and inter-session" conditions on a 50-word silent corpus from 2 speakers (Abstract). Other later depth and command-word systems exist in the collection, e.g. "Watch Your Mouth: Silent Speech Recognition with Depth Sensing" (CHI 2024, doi:10.1145/3613904.3642092), which bears directly on the target's depth stream; its headline accuracy is unverified here.
- Fix: either name Kang's conditions (8 letters, one wearer, random trial split) or replace the today anchor with Wagner 2022 (50 silent words, 99.17% multi-session and 88.87% inter-session, speaker-dependent). Soften or drop the "no longer rests on hand-crafted features" sentence, or support it with more than one 8-class study.

### M2. "Roughly halved the group's own 72.1%" compares different modality pairs
- Location: Verdict, sentence 1.
- Evidence: Sec. 2.1 confirms the 72.1%, and it belongs to Video plus Depth: "the best result for an isolated digit recognition task was found for Video plus Depth with 72.1% error rate". In the target, the same pair gives 69.4% before selection and 56.1% after (Table 3). The halving to 34.3% therefore comes mostly from switching to Video+UDS and a linear SVM, not from selection. The target does not say whether the 2013 run used the same 180 utterances; `extra.json` already lists this as open.
- Fix: say that on the same Video+Depth pair, error went from 72.1% (2013) to 69.4% without selection and 56.1% with it (Table 3). Keep "halved" only with the note that the halving comes from another modality pair and classifier.

### M3. The closest same-sensor digit comparator is cited, but not used for the standing or the fusion critique
- Location: Verdict and standing; "Where the claims outrun the evidence", Fusion bullet; "What the field needs next", second bullet.
- Evidence: Galatas et al. 2012 [9], which the target cites as its ref. 7, use the same Kinect sensor on digits. They report 43.60% word accuracy for video only and 20.72% for depth only after two-stage LDA (Table 1), on connected digits with an 11-word vocabulary from 14 speakers in a random 2/3-1/3 split (Sec. 4). The target's selected video (34.4% error, 65.6% accuracy<!--calc-->) and depth (64.4% error) are better on the easier isolated-digit task. The standing does not mention this same-sensor comparison, in which the target looks ahead. The same Table 1 also shows that single-stream concatenation of video and depth (41.29%) scored below video alone (43.60%), while a weighted two-stream HMM (44.39%) scored above it. That is a prior result predicting the target's fusion outcome, and it directly supports the recommendation to "normalize and weight each stream".
- Fix: add one clause to the standing: same sensor, connected rather than isolated digits, target ahead on video. Cite [9] Table 1 in the Fusion bullet and in the next-step bullet as prior evidence that feature concatenation of Kinect streams falls below the best stream while weighted stream fusion does not.

### M4. The authors' own caveat on fusion is presented as the review's finding
- Location: Verdict, sentence 4 ("The multimodal case is not made ..."); Fusion bullet.
- Evidence: the authors state this themselves in Sec. 5: "(2) after applying FS, similar levels of error rates can be achieved to the ones attained individually, with noticeable improvements for the case of Depth input." The rules require caveats the authors state to be credited to them, with their location. The genuine finding is the contradiction between that admission and the Abstract ("FS is also useful as pre-processing for feature fusion"), the Sec. 6 headline ("the highest improvement was found ... for Video combined with UDS") and the Sec. 1 aim. The review already quotes Sec. 6 and Sec. 1, but does not credit Sec. 5.
- Fix: in the Fusion bullet, credit Sec. 5 point (2), then state the contradiction with the Abstract and Sec. 6. In the Verdict, phrase it as "the authors concede in Sec. 5 that fused and single-stream errors are similar, yet headline the fused gain".

### M5. Verdict sentence 3 over-generalises, and it states as fact what the Questions still ask
- Location: Verdict, sentence 3; `row.json` `limitations` ("Thresholds chosen on test folds").
- Evidence: (a) "For EMG and Doppler it is within the reported intervals" holds for SVM and kNN. For EMG with DTW, error drops from 83.9 ±2.7 to 67.8 ±6.3 (Tables 1-2; 19.2% relative), well outside the intervals; that DTW baseline is weak. The body bullet correctly says "With SVM". (b) "Every value is the best of a threshold range" also covers Table 1, which has no threshold. (c) "Scored on the test folds" is stated as fact, but the paper only says it reports "the best results ... considering MS values between 0.1 and 0.9" (Sec. 4.2) and describes no validation split. The Questions section then asks whether the threshold and filter were chosen on the test folds.
- Fix: "With SVM, the EMG and Doppler gains lie within the reported intervals. Every Table 2-3 value is the best of nine thresholds and four filters, and no validation split is described, so these maxima are taken on the folds that report the error." Apply the same wording to `row.json` `limitations`.

### M6. The usual-approach count is a keyword-tier count presented as a design count, and one counted study contradicts the inclusion rule
- Location: M06 **Usual approach** ("23 project their sensor features ..."); table M06 row; Appendix; `slots.json` M06 (`matched` 23, `matched_tier` "pattern match").
- Evidence: the Appendix labels the 23 "(keyword matches)", and every one of the 23 audit decisions carries the generic reason "non-acoustic speech recognizer with a recognition or classification score". The body states it as a confirmed design count. Among the 23 is Galatas 2012 (doi-10.5281-zenodo.43183), an audio-visual recognizer, although the inclusion rule says "lip-video-only and audio-visual recognizers excluded from the count". It is admitted only through its depth stream, and the rule does not say so. The keyword "lda" also matches LDA used as a classifier, e.g. Chan [4], where LDA is the classifier and PCA is the projection; that study is still a projection case through PCA.
- Fix: either remove Galatas from the count (22 of 37<!--calc-->) or state in the inclusion rule that depth-video recognizers reporting video-only or depth-only results are admitted. In the body, write "23 of 38 by keyword match" in plain words, e.g. "23 of 38 name PCA, LDA, eigen-images or MLLT as a projection step". Do not write "pattern match" before the Appendix.

---

## Low

### L1. Process notes in JSON fields and in the Appendix
- Location: `extra.json` `verification_status.open_items` (both items: "is taken from the target's Sec. 2.1", "have no source text in the collection; their reduction design is taken from the target's description"); audit `decision_reason` for the 6 `cited:target-ref-*` candidates ("no source text in the collection"); Appendix ("6 decoders the target cites without a source text in the collection").
- Evidence: the writer lessons forbid process notes in JSON fields, and these sentences describe how the review was made, not a gap in the paper.
- Fix: "Six decoders the target cites are counted with the design the target attributes to them (Secs. 1, 2.1, 3.1)". Rephrase the open item as a question about the paper: "Whether the 2013 result used the same recordings is not stated (Sec. 2.1)."

### L2. Two internal inconsistencies in the target that the review misses
- Location: "Where the claims outrun the evidence", or Questions.
- Evidence: (a) Sec. 4.3 says Video combined with EMG "improves ... the results of EMG with 2.4%". But Table 1 EMG/SVM is 46.7% and Table 3 Video+EMG before selection is 46.1%, a 1.3% relative change<!--calc-->. The 2.4% is the after-selection gain in Table 3 (46.1% to 45.0%). (b) Sec. 4.1 says "The SVM classifier attains the best average accuracy, 55.5%, followed by the kNN classifier with 64.9%". These are mean error rates, not accuracies. The SVM row of Table 1 averages 55.5%, but the kNN row averages 64.0%<!--calc-->, not 64.9%.
- Fix: optional one-line bullet or question; both reinforce the "wording stronger than the data" point.

### L3. Wrong first-public year in the audit
- Location: M06 audit, candidate doi-10.5220-0003786100910100 (`first_public` 2010).
- Evidence: Crossref and the reference list give BIOSIGNALS 2012. It is a prior either way, so no count changes.
- Fix: set it to 2012.

### L4. Page ranges missing in the reference list
- Location: refs [3], [4], [6], [8].
- Evidence: Crossref gives 450-453 for [3], 1727-1730 for [4], 2037-2040 for [6] and 1205-1208 for [8]. All 9 DOIs in the reference list resolve to the stated titles, venues and years, and refs [1], [7], [9], [10] and [5] are correct as given.
- Fix: add the pages.

### L5. The body is at the length cap
- Location: whole body.
- Evidence: 6,946 characters from Verdict to the Appendix, including markup. The rule sets the range at 2,500-7,000 and says not to fill to the cap. The fixes above add text.
- Fix: trim when applying H1-M5, e.g. the M06 State of the art second sentence (M1) and the duplicated fusion numbers between the Verdict and the Fusion bullet.

### L6. Missing question on the utterance representation
- Location: Questions for the authors.
- Evidence: features are per frame (192, 117 and 775 dimensions; Sec. 3.2), yet kNN and the linear SVM classify whole utterances (Sec. 3.4). How frames become a fixed-length utterance vector is not stated, and it determines what the relevance filters rank.
- Fix: add "How were variable-length frame sequences turned into utterance vectors for kNN and SVM, and were features ranked per frame or per utterance?"

### L7. The speaking-mode bullet could cite the target's own wording
- Location: Speaking-mode bullet.
- Evidence: the claim that the mode is not stated is correct. Sec. 3.1 says only "Each utterance was pronounced individually", which suggests audible speech, while the Abstract calls the data "silent speech data". Naming this tension makes the point stronger than an absence alone.
- Fix: optional; quote both phrases.

---

## Checks that passed
- Table numbers in the Verdict and bullets match Tables 1-3: 53.9, 34.4, 34.3, 45.0, 46.1, 46.7, 50.6, 47.8, 53.7, the ±3.7 to ±5.3 intervals, and the 40.6-42.8 SVM video range.
- The 72.1% appears in Sec. 2.1 as stated (Video plus Depth). "Roughly halved" is correct arithmetic: 34.3/72.1 = 0.48, and it carries a `<!--calc-->` mark.
- M06 priors: Scanlon 2004 (mutual-information selection of lip DCT features, "reducing word error rate by as much as 20% relative"), Gurban & Thiran 2009 (redundancy-penalized selection "better than linear discriminant analysis"; target ref. 19, Sec. 2.2) and Sridhar 2010 (80.6% against 79.6% with 11 sensors, Abstract; Sec. 6 says 79.7%) are all correctly reported. `standard` is well supported, because the target applies an existing filter (its ref. 28) to new streams.
- Audit tally: 38 priors = 23 projection, 9 with no reduction step, 4 not described, 1 sensor subset only, 1 mutual-information selection. The Appendix matches the audit, and the "other 5" arithmetic is correct.
- Galatas 36.91% to 43.60% (video) and 18.20% to 20.72% (depth) match Table 1 of [9].
- Florescu 65.3% silent against 81% vocalized (fixed system) and 4 speakers match Table 2 and Sec. 3 of [3].
- Every quote in notes.json (115 of 115) is in the cited source text. The quoted target phrases in the review ("for Video combined with UDS", "the strongest points", "the best results", "a few exceptions", "FS techniques improve the results of all considered modalities") are exact.
- All DOIs resolve correctly (Crossref; Zenodo for [9]).
- New rules: the first Verdict sentence gives the standing; `standing` is present in verdict.json and in its slug copy, which are identical; `short` has no slot codes and opens with the standing; no pipeline vocabulary before the Appendix; `matched` is an integer only where an audit exists; the Verdict has 4 sentences.
- No Japanese, no names of our tools' models, and no rules.txt phrases appear in the review, slots, verdict, plan, refs, row or bib files. "Pattern match" and "slot-filled" appear only as `matched_tier` labels and in the Appendix. All 76 audit candidates carry non-null pids; 6 of them are `cited:target-ref-*` placeholders for cited decoders that have no collection id.

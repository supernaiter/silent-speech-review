# Evaluator: a language model separate from the writer

Review evaluated: "Resolution Limits on Visual Speech Recognition" (Bear, Harvey, Theobald, Lan, ICIP 2014, pp. 1371–1375, doi:10.1109/ICIP.2014.7025274). Date: 2026-12-06.

Summary: 2 high, 5 medium, 12 low (19 findings). The verdicts (M05 standard, M12 standard) survive every finding; the high findings change counts and one line of evidence, not the verdicts.

Checked and correct: the dating window (prior before 2014-04, [concurrent] 2014-04 to 2015-04, [later] after) for a target first public 2014-10; the Table 4 sums (T1 996.4 to 1061.2, +6.5%; T2 866.6 to 870.4, +0.4%); 26 and 17 resting lip pixels (§4); tracking and shape features held at 1440×1080 (§2); the M12 counts (speaker-independent 56, speaker-dependent 34, spread or significance 36 of 134 prior, mention counts); two talkers, talker-dependent models, 42 of 108 lines drawn five times, error bars of one standard error (§3, Figs. 6–7); every quotation from the target appears verbatim; Koumparoulis et al. 5.07% at 60×60 against 8.702% at 16×16 (+80px ROI, 11-word connected digits, multi-speaker split, no LM; 72% relative) agrees with the published ROI-size review; Heckmann et al. (2003) is absent from the target's reference list and does sweep JPEG quality from 40 to 2 and shift the mouth region; the LiteVSR and VLRF statements match their sources; all eight DOIs resolve to the named works; the two reused topic tables are append-only on top of origin/main (all published keys, candidates and earlier entries unchanged; only new keys, new paper-read entries after the existing ones, and the slug in used_by); no Japanese, Chinese or Korean text.

---

## H1. A second prior resolution comparison is in the population but not counted

- Severity: high
- Location: Verdict; M05 "Usual approach"; Where the claims outrun the evidence, second bullet ("1 of 134"); 13-components table M05 row (133); Appendix M05 entry; extra.json M05 counts; appended M05 topic-table entry (classification and usual-approach note).
- Evidence: Vanegas, Tanaka, Tokuda, Kitamura, "HMM-based visual speech recognition using intensity and location normalization" (ICSLP 1998, wiki id isca-vanegas98_icslp) is in this review's prior population (it is among the 111 mouth-RoI decoders) but is not counted as a resolution comparison. On speaker-independent Tulips1 (leave-one-speaker-out) it compares three subsampling block sizes, 5×5, 10×5 and 20×5 pixels (Fig. 1), and reads the outcome as resolution: "a large block size or a small number of 2D-DCT coefficients give a rough spatial resolution" (§4.1), and "it is effective to use a feature vector with some degree of higher spatial resolution" (§5). The best block size changes with location normalisation (20×5 best with intensity normalisation only; 5×5 best, 94.8%, with location normalisation). Vanegas et al. (2000) refer back to these "Preliminary experiments", so the 2000 paper is the second, narrower design (two block sizes) by the same group, not the only one. This is a separate earlier paper, not a version of the 2000 article, so by the counting rule it is a distinct same-group prior. The published ROI-size review (resolution designs before 2017-02: this target, Noda et al., Vanegas 2000; Lee 2001 DCT blocks excluded) misses it too.
- Fix: count 2 of 134 prior resolution comparisons (both by the Vanegas–Tokuda–Kitamura group, pixel-block subsampling, speaker-independent digits), so one fixed resolution in 132. Replace "The exception compares" with a two-paper statement (three block sizes on Tulips1, 1998; two on Tulips1 and M2VTS, 2000), cite the 1998 paper, and update the M05 row (`matched` 132), extra.json and the appended M05 entry (new keys only). Verdict stays standard. Tell the owner the ROI-size review's count of 3 has the same gap.

## H2. The [concurrent] SPIE paper is counted as a resolution design but runs no resolution experiment

- Severity: high
- Location: M05 evidence paragraph (sentence on the group's [concurrent] paper); Appendix M05 ("[Concurrent] 13: resolution comparison 2 [3], [8]"); appended M05 classification (concurrent resolution comparisons) and its paper-read entry for the SPIE paper.
- Evidence: Bear, Owen, Harvey, Theobald (SPIE 9253, 2014) contains no down-sampling experiment. In §1 it restates this target, which it cites as its reference 9: "In practice, it was reported in 9 that, provided the tracking was perfect, then fewer than 10 pixels can give acceptable results." The published ROI-size classification already records that this paper "summarises the 2014 study". So "puts the bound at fewer than 10 pixels" presents a restatement of the target as if it were a separate result, and the [concurrent] count of 2 should be 1 (Noda et al.).
- Fix: [concurrent] resolution comparisons 1 [3]; in the M05 paragraph, say that the group's companion paper restates the result as "fewer than 10 pixels", which disagrees with the four-pixel figure, and makes it conditional on perfect tracking. The same sentence (§1) also gives the group's own account of the practice the target argues against: "at least a couple of hundred pixels to span the lips". That sentence belongs in the "contrary to common practice" bullet (see M3). Remove the SPIE paper from the concurrent resolution-comparison list in the new M05 keys.

## M1. The five test folds must overlap; the question to the authors has an arithmetic answer, and the authors' fold caveat is not credited

- Severity: medium
- Location: M12 evidence ("The test folds are random draws whose overlap is not stated (§3)"); Questions for the authors, first question; What the field needs next, M12 item.
- Evidence: five test folds of 42 lines each need 210 lines, but the poem has 108 lines (§3: "a test fold is randomly selected as 42 of the 108 lines"), so the test sets necessarily overlap and "five-fold cross-validation" is repeated random holdout (inference). The authors concede that "Visemes cannot be equally represented in all folds" (§3). They also attribute the shape-only curve's variation to "cross-fold validation error" and say it is "within an error bar" (§4). The review does not report either statement before criticising the folds.
- Fix: state that the folds overlap by construction (5×42 > 108, inference), so the standard error is over correlated holdouts. Credit the authors' §3 and §4 caveats first. Rephrase the first question to ask about the seed and the overlap of each line across folds, not whether the folds are disjoint.

## M2. The M12 table cell and verdict do not match the usual approach that was recorded

- Severity: medium
- Location: 13-components table, M12 row ("Speaker-independent named (mentions) … pattern match 56", verdict standard); M12 section ("Verdict: standard." with no reason).
- Evidence: the appended M12 usual-approach design is "both partitions in use: speaker-independent named, speaker-dependent named". The slots field shows only "Speaker-independent named", so the row puts a talker-dependent study beside a speaker-independent usual approach and still says standard. The published ROI-size review states its reason (fewer than half of prior decoders name SI testing).
- Fix: change the M12 field to "Both partitions named (SI 56, SD 34 mentions), of 134 prior". Add a short clause on why the verdict is standard: mention counts of 56 against 34 do not settle a single usual partition, and the target's standard-error bars match a practice that 36 of 134 name.

## M3. "Contrary to common practice": the authors' cited examples are not credited, and the 5-of-134 proxy is weak

- Severity: medium
- Location: Where the claims outrun the evidence, third bullet.
- Evidence: §5 supports the practice with two citations: "modern experiments in lip-reading usually take place with high-resolution video ([16] and [1] for example)". The review calls it "asserted, not shown" without mentioning them. The 5 of 134 counts only literal high-definition terms and 1920×1080, 1440×1080, 1280×720, 720p or 1080p. Common corpora of the period (720×576 or 640×480 capture) are not counted, although they give far more than four lip pixels. So the count cannot show that high-resolution capture was uncommon. The group's companion paper describes the belief being challenged as "at least a couple of hundred pixels to span the lips" (H2).
- Fix: report the two citations first, label 5 of 134 as a mention count of high-definition terms only, and recast the point: the paper shows that the assumed requirement is not needed for its task, but not that the field's practice was to require it. The evidence offered is two citations.

## M4. Absence claim for later work rests on a narrow phrase pattern with no recall step

- Severity: medium
- Location: M05 "State of the art" ("0 of 719 [later] decoders outside the authors' group does … so the four-pixel value has no like-for-like successor").
- Evidence: the lip-pixel pattern matches only a few phrasings (pixels across or between the lips, lip height … pixels, pixels per lip, lip or mouth height or opening … N pixels). A zero from such a pattern can only bound the count from below. No recall sample is reported for this topic. The "Known-item recall 1.0 (published)" in the Appendix belongs to the earlier topic's seed set, not to this claim. "No like-for-like successor" also overlooks the group's own two later restatements, which the same Appendix sentence counts.
- Fix: write "0 of 719 [later] decoders outside the authors' group match the lip-pixel pattern (pattern match, mention count, Appendix)". Replace "no like-for-like successor" with "no independent test in lip pixels", or run the recall step and report it. Label the recall figure as the earlier topic's or compute one for this topic.

## M5. "Perfect tracking" and "the threshold is clear for one talker" go beyond the evidence

- Severity: medium
- Location: Verdict ("the sweep degrades appearance under perfect tracking"); Where the claims outrun the evidence, fourth bullet ("the threshold is clear for one talker").
- Evidence: §2 fits AAMs at full resolution from 10 or 11 hand-labelled key frames. That is full-resolution tracking, and nothing in the paper shows it is perfect; the word "perfect" comes from the SPIE restatement (H2). The Table 4 argument uses two resolutions, one either side of four pixels, from a table that names neither its features nor its word network. The authors' threshold rests on the Figs. 6–7 curves for both talkers (§4: "clear inflection point at around four pixels"). Table 4 can weaken the T2 case, but it cannot alone establish that the threshold is "clear" for T1 and absent for T2.
- Fix: write "under full-resolution tracking". Change the bullet's last clause to "Table 4 supports the threshold for T1 but barely for T2 (inference); the figures carry the claim for both". Both changes keep the length about the same.

## L1. Process wording remains in verification_status

- Severity: low
- Location: extra.json and the assembled review JSON, verification_status, the last two items (the item on the Vanegas et al. locator and the item on figure values).
- Evidence: the first explains why a locator was chosen for lack of a DOI. It is a note on locator choice rather than an open item. The second describes how figure values were handled.
- Fix: drop both items, or reduce the first to a bibliographic fact (IEICE Trans. Inf. & Syst. E83-D(11), 1969–1977, publisher page). Keep only open items: the Table 4 and fourfold calculations, which are reviewer inferences.

## L2. Process wording in the notes

- Severity: low
- Location: notes.json, entry t1, condition field.
- Evidence: the field ends with a remark that the priority claim was not checked by us. Entries t59 to t68 also carry the literal string "None" in their value and condition fields.
- Fix: replace the remark with the substantive statement (the claim is tested in the Appendix: 2 prior resolution comparisons, see H1). Leave the fields empty instead of "None".

## L3. Process phrasing in the appended topic-table entries

- Severity: low
- Location: appended M05 and M12 entries, population description of the dated counts.
- Evidence: the population text describes how versions and exclusions were made, through lists that were "checked", and how missing titles were filled in. This repeats the template of earlier entries, but these are new entries and will be published.
- Fix: in the new keys only, describe the population by what it contains (decoders with camera input; versions merged; perception, synthesis, enhancement, separation, corpora without decoders and reviews excluded) without the process clauses. Leave the earlier entries untouched.

## L4. Role and timing conflict in the appended paper-read entries

- Severity: low
- Location: appended M05 paper-read entries for Noda et al. and for the SPIE paper.
- Evidence: both have role "prior" and timing "concurrent". The review correctly labels them [concurrent] and never treats them as prior work.
- Fix: use a role that does not say prior (for example "concurrent" or "comparison"), or explain in the entry that the role means "deciding comparison". Drop the SPIE entry as a resolution design (H2).

## L5. LiteVSR year is inconsistent

- Severity: low
- Location: M05 "State of the art" ("on LRS2 and LRS3 (2024)") against the appended M05 state-of-the-art note ("2023") and the reference (first public 2023-12).
- Fix: use one year, "2024 (first public 2023-12)", or 2023 everywhere.

## L6. M12 state of the art: conditions missing and venue outdated

- Severity: low
- Location: M12 "State of the art"; reference 9.
- Evidence: the line gives LRW 93.2 ± 0.1% over three seeds, but not the deciding conditions: 500-word isolated words, visual only, test speakers not disjoint from training. SyncVSR appeared at Interspeech 2024 (doi:10.21437/Interspeech.2024-432); the reference lists only the arXiv preprint. The published ROI-size review cites it the same way, so the venue fix applies to both.
- Fix: add "500 words, test speakers not held out" to the line, and add the Interspeech 2024 venue and DOI to the reference.

## L7. "18 down-sampled copies" counts the original

- Severity: low
- Location: 13-components table, M05 cell; M05 "Usual approach" ("18 down-sampled copies of one recording").
- Evidence: Table 2 lists 18 resolutions including 1440×1080 itself, so there are 17 down-sampled sets plus the original.
- Fix: "18 resolutions, 1440×1080 to 42×32" or "17 down-sampled copies and the original".

## L8. Conditions of the Vanegas (2000) numbers are incomplete

- Severity: low
- Location: M05 "Usual approach" ("74.5% against 74.2% on speaker-independent M2VTS digits").
- Evidence: both values follow the second iteration of lip-location-normalised training (Sec. 4.2). The same paper also reports Tulips1, 94.8% against 92.7% (Sec. 3.2), in the same direction.
- Fix: add "after location-normalised training" and, if space allows, the Tulips1 pair. Combine with H1.

## L9. Noda et al.'s change should be given in relative terms

- Severity: low
- Location: M05 evidence ("mean phoneme rates of 43.15% at 16×16 against 47.91% at 64×64").
- Evidence: the drop is 4.76 points, about 10% relative (inference), at phoneme level. At word level, the authors call the effect "not prominent" (Sec. 4). The input is a 128×128 mouth crop resized, so lip height in pixels is unknown.
- Fix: add "(10% relative, inference)" and say that the word-level effect was not prominent.

## L10. The target's same-group cited works are not named in the Appendix

- Severity: low
- Location: Appendix M05 entry.
- Evidence: the target relies on its own group's earlier work for the high-resolution practice and for off-axis and outdoor robustness: Bowden et al., SPIE 8546 (2012) and SPIE 8901 (2013); Lan, Theobald, Harvey, ICME 2012 (§1, §5). None of these is in the wiki. The rules ask that same-group priors and cited priors missing from the population be named and labelled.
- Fix: add one Appendix line naming these three as cited same-group works that the population does not contain, with their designs not classified.

## L11. Human image-size studies are not mentioned

- Severity: low
- Location: Where the claims outrun the evidence, second bullet ("Not yet a systematic study").
- Evidence: human lip-reading studies of facial image size existed before 2014 (Jordan and Sergeant, 1998, cited in the wiki's Jordan, McCotter and Thomas, 2000). They are perception studies, outside the decoder population, so no count changes.
- Fix: optional. If space allows, add a clause that the human question had been studied and the machine question had not, apart from the pixel-block comparisons (H1).

## L12. Body length leaves no room for fixes

- Severity: low
- Location: whole body (6,967 of 7,000 characters).
- Evidence: H1, H2 and M1–M5 add clauses.
- Fix: make room by shortening the M05 sentence on deep-model crops ("The deep-model crops … do not test the threshold") and the closing restatement of the M05 verdict, which repeats the Verdict section.

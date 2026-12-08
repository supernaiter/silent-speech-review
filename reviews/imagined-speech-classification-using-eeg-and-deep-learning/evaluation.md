# Evaluator: a language model separate from the writer

Review: imagined-speech-classification-using-eeg-and-deep-learning (body 6,927 of 7,000 characters). Target text: the published Bioengineering 10(6):649 article, which matches the review's target. Checked against the target's text, the source passages of [2], [3], [4], [6], [7], [8], [11], [12] and [13], the notes, slots, verdict, extra, row and the three audits.

Confirmed and needing no change:
- The recording-order facts in §4: "up, was always the first to be imagined", the "potential flaw" caveat and "excellent".
- The 10–100 Hz band against EMG's "20-200 Hz oscillations" in [13].
- Ref. 29 [6] has no classifier: Stephan et al. report only behavioural task accuracy.
- The output layer is described twice: a ReLU one-vector output (§2.5) and "two fully connected and SoftMax output layers" (§2.5).
- Recording time: one hour (§2.2), 100 min (§3), and 100 recordings of about 2 min.
- Precision is defined with "true positive and false negative" (§3).
- The binomial bound: P(X ≥ 27 | n = 80, p = 0.25) = 0.0499, so 27 of 80 = 33.75% is correct.
- The Pawar mean: 47.92% is the BA3 (whole-head) average in Table 1.
- The Van Dyck figures: in Supplementary Table 4 the nCV columns for Nieto 2022 are 25.0, 23.7, 24.1, 23.0, 24.4, 23.5 and 25.2, giving 23.0–25.2, with chance 25.0. The preprint was posted 2026-05-21, so [later] is correct.
- The Nguyen passages: "No specific effect" and the 99.3 ± 1.4% figure.
- Every DOI that could be checked.
- The CSCI 2022-12 paper is inside the 2022-10 to 2023-10 window, so [concurrent] is correct.
- WST before 2022-10: a term search of all source texts for wavelet scattering, scattering transform, scattering coefficient or network, scatnet and kymatio finds no EEG speech decoder before 2022-10. Marcheret 2015 is visual speech, and the other hits are optics or muscle reviews. An outside web search found no counterexample either.
- The 50/15 denominators are the same in M06 and M12. M05 uses 14 without text because Wang 2013 is classified through [2] (see #12).
- No banned wording, process notes, model names or Japanese text in the published text or the JSON values. `human_verified` is a schema key.

## Findings

### 1. Major: the Nguyen 99.3% is carried over to the target without its conditions, and the first finding is credited to the wrong study
- **Location:** Verdict sentence 3 ("an exposure shown to lift accuracy to 99.3% [2]"); M12 paragraph ("Nguyen et al. report that block-recorded words score high and fall to chance in random order, and reproduce it at 99.3% (§4) [2]"); verdict.json `position`; row `expert_take_long`.
- **Evidence:** In [2] Sec. 1, the drop to chance under random order is Porbadnigk et al.'s result, which Nguyen et al. only relay: "Porbadnigk et al [9] later revealed ... if the words are recorded in a random order, the accuracy dropped to the chance level." The 99.3% comes from one subject (S8) imagining three vowels, 55 times in a row per section. Overlapping 2-s epochs were cut from 11-s blocks and scored with "10 cross validations and 20% evaluation" (their Sec. 4). That exposure is epochs from the same block falling on both sides of the split. In the target, each recording is one example, so any order effect works through drift between recordings, not through overlap within a recording. The "(§4)" in the M12 sentence also reads as the target's §4.
- **Fix:**
  - Verdict: "...up was always imagined first (§4); block recording inflates accuracy (99.3% for three vowels, one participant, overlapping epochs [2])."
  - M12: "Block-recorded words fall to chance in random order (Porbadnigk et al., as reported by [2]); a block-protocol rerun gave 99.3% for three vowels in one participant [2]."
  - This rewording is about the same length as the current text.

### 2. Major: the cross-protocol comparisons in the Verdict and M06 lack the conditions on both sides
- **Location:** Verdict sentence 5; M06 paragraph ("The 92.50% exceeds the 47.92% English-word prior by 44.58 points (93% relative) with eight instead of 64 channels (inference)"); verdict.json `position`.
- **Evidence:**
  - Pawar 47.92% [3]: the BA3 (whole-head, 64-channel) kernel-ELM mean over six participants. Models are per subject, 50 trials per word over two sessions, trials in pseudorandom order, and parameters chosen by tenfold cross-validation.
  - Van Dyck [4]: the words are Spanish (arriba, abajo, derecha, izquierda). The 2.5-s trials are scored as balanced accuracy, per subject, under nested 5×5 cross-validation.
  - The target: one model pooled over four participants, one 80/20 split, and each example a whole recording with 60 s of imagery.
  - "On the same four direction words" governs both clauses, but it is wrong for [4].
  - The "44.58 points (93% relative)" sentence puts the two numbers side by side as a gap and then dismisses the gap. Rules.txt forbids comparing across protocols as if like-for-like.
- **Fix:**
  - Verdict: "Per-subject cross-validation on the same four English words averaged 47.92% with 64 channels [3], and a [later] nested benchmark on their Spanish equivalents gives 23.0% to 25.2% at 25.0% chance [4]; ..."
  - Delete the "exceeds ... by 44.58 points (93% relative)" sentence in M06 and keep "the M12 protocol explains it more simply" as a clause on the preceding sentence. Net saving is about 100 characters.

### 3. Major: the M05 state-of-the-art line reports no result on the sensor step
- **Location:** M05 `**State of the art:**`; slots.json M05 `sota`; extra.json M05 `state_of_the_art`.
- **Evidence:**
  - Van Dyck [4] is a decoder benchmark at chance on a fixed 128-electrode montage. It says nothing about how channel count or channel placement changes accuracy.
  - The published M05 a-priori-subset table already holds a read channel-subset result: doi-10.1016-j.imu.2024.101491, 75.2% with 19 backward-selected channels against 71.2% with all 64 (`read_fulltext`, Table 2). The audit's candidates also include an 8-electrode result: doi-10.3390-eng6040075, 2025, 96% kNN, not read.
  - The rules say a state-of-the-art line must cite a result on that slot's own step.
- **Fix:** Use the read channel-subset result with its conditions: five classes, 10-fold CV, subject pooling not stated, 19 of 64 channels, 75.2% against 71.2%. Mark it [later] relative to the target. Alternatively, read eng6040075 and use it if its protocol holds. Keep [4] only as the field-level reference in M06 and M12. The length is about the same.

### 4. Major: a one-mention term count is shown as a design count in the Verdict, the table and the JSON
- **Location:** Verdict ("where 37 of 50 priors cross-validate (Appendix)"); table M12 "Cross-validation (37 of 50)"; verdict.json `position` and row `expert_take_long` ("37 of 50 priors cross-validate").
- **Evidence:**
  - The M12 inclusion rule for this review says "Terms count at one mention in the article text", so a mention in related work counts. The M12 section labels the figure correctly as "mention counts".
  - The Verdict, the table field (matched = null, but the count is shown through `field`) and the JSON present it as a design count.
  - The brief, under component table counts, requires design counts in the table. Mention counts must be labelled.
  - M06's 38 and 15 use a three-mention threshold and are labelled "term search, upper bound" in the body, but carry no label in the table field.
- **Fix:**
  - Verdict: "...where cross-validation is named in 37 of 50 priors (mention count, Appendix)".
  - Table: field "Cross-validation (mentioned in 37 of 50)". Alternatively, drop the count from the field to match matched = null.
  - Use the same labels in verdict.json and the row.
  - About +25 characters.

### 5. Major: the text does not say how the "behind" rule is met
- **Location:** M12 closing sentence ("Verdict: behind, by the best comparable work [2]").
- **Evidence:**
  - Rules.txt: "behind needs >=3 earlier comparable … papers in the same setting, best one read and named; say explicitly how the rule is met."
  - The condition is met by the papers that were read: [11], [12] and [2] bound or test chance; [2] and [3] use cross-validation.
  - The text never says so, and the only count it gives is the mention count (#4).
  - [3] has the same four words, pseudorandom order and tenfold CV. It is at least as close a comparable as [2], so naming [2] as "best" needs a reason: [2] alone also tests the block-order effect.
- **Fix:** "Verdict: behind: [11], [12] and [2] bound or test chance and [2] and [3] cross-validate, all read; best comparable [2], which also tests block order." About +90 characters; cover it with the cuts in #2 and #9.

### 6. Minor: the claim about WST in visual speech reads wider than the evidence
- **Location:** M06 Usual approach ("before 2022-10 it is used only in visual speech, replacing DCT lip features [5]").
- **Evidence:** The Appendix limits the evidence to the term search over the 9,071 records, which are speech and neural-decoding papers. Unqualified, the sentence also covers EEG uses of WST outside speech (seizure, motor imagery), which this search cannot speak to. The same-group CSCI 2022 wheelchair paper [14] is itself an EEG use of WST, though [concurrent].
- **Fix:** "...WST is in none of the 50; among the 26 speech and neural records that name it, the only earlier use is visual speech [5] (Appendix)." About the same length.

### 7. Minor: command order is called both reported and unreported
- **Location:** M12 ("up was always imagined first (§4), and sessions and command order are unreported (§2.2)"); slots.json M04 note; row `en.session` ("Sessions and command order not reported").
- **Evidence:** §4 gives one ordering fact ("The first command, up, was always the first to be imagined"). It does not say whether the 25 recordings of each command were consecutive. The Verdict still calls blocked order "the strongest confound", which goes beyond what §4 states.
- **Fix:**
  - M12: "...sessions and the order beyond up-first are unreported (§2.2)".
  - Verdict: "up was always imagined first (§4), suggesting command blocks (inference)".
  - Row `en.session`: "Sessions not reported; up always first".

### 8. Minor: the Pawar "misquote" bullet blames the target for wording taken from Pawar's own abstract
- **Location:** Where the claims outrun the evidence, last bullet.
- **Evidence:** Pawar's abstract reads: "We achieved a maximum multiclass and binary classification accuracy of (49.77%) and (85.57%) respectively." The target reproduces both maxima correctly and drops only "multiclass and binary", which leaves "respectively" with nothing to refer to. The values are not misquoted. The 47.92% mean is already given in the Verdict.
- **Fix:** Delete the bullet (saves about 170 characters, which pays for #5). Alternatively: "Ref. 26's 49.77% and 85.57% (§1) lose their referents: best participant, four-class, and best binary pair [3]."

### 9. Minor: the 80,480-sample check reports only one reading
- **Location:** Where the claims outrun the evidence, recording-time bullet.
- **Evidence:** Notes t71 gives two readings: 321.9 s on one channel, or 40.2 s per channel if all eight channels are concatenated. The second reading is also inconsistent, because it is shorter than the 60-s imagery, but the review shows only the first.
- **Fix:** "...80,480 samples at 250 Hz are 321.9 s on one channel or 40.2 s per channel over eight, matching neither the 60-s imagery nor the 2-min recording (inference)." About +60 characters.

### 10. Minor: the year of Nguyen et al. differs between the files
- **Location:** verdict.json `position` and row `expert_take_long` say "Nguyen et al. 2017"; References [2] says 2018; the audit says "Nguyen 2017".
- **Evidence:** J. Neural Eng. 15(1) 016002 carries "© 2017 IOP Publishing" and is dated 2018 in the issue. The rule is one year per work across text, JSON and References.
- **Fix:** Use 2018 in verdict.json and the row, matching References. Alternatively, state the first-public year 2017 in the reference note.

### 11. Minor: the M05 a-priori-subset count mixes denominators
- **Location:** M05 Usual approach ("a-priori language-area subsets in 8"); slots.json M05 note ("a-priori subsets in 8 (Appendix)").
- **Evidence:** The Appendix says "8 (7 with text, Wang 2013 as reported by [2])". Wang 2013 belongs to the 15 papers without text, so "8" sitting next to the "of 50" counts crosses two bases.
- **Fix:** "...a-priori subsets in 7 of 50 (8 of 65 with Wang 2013 via [2])", or use 7 in the body. About +20 characters.

### 12. Minor: the ref. 21 miscitation in the notes is not used
- **Location:** M05 paragraph.
- **Evidence:**
  - The target credits "Wang et al. [21]" with showing that Broca and Wernicke channels are "highly significant", using CSP and ERSP (§1).
  - Ref. 21 in the target's list is "Wang, H.E.; Bénar, C.G.; ... A systematic framework for functional connectivity measures. Front. Neurosci. 2014", a methods paper (notes t75, t76).
  - The study the target describes matches Wang et al. 2013 as reported by [2], which found "No specific effect" of the 15-channel Broca–Wernicke montage. That finding contradicts the target's citation.
  - This misattribution supports the M05 point, and it is the same kind of finding the review already makes for ref. 29.
- **Fix:** In M05, change "Wang et al.'s Broca–Wernicke montage had ..." to "Ref. 21 is a connectivity-methods paper; Wang et al.'s 2013 Broca–Wernicke montage had 'No specific effect' against 30 channels [2]." About +45 characters.

### 13. Minor: priors in the target's own reference list that are missing from the collection are not named
- **Location:** Appendix, population paragraph.
- **Evidence:**
  - Rules.txt asks for priors missing from the collection to be named, described through the target's citation.
  - The target contrasts its design with [24, 25]. Its ref. 25, Koizumi, Ueda and Nakao (EMBC 2018), is described as "30 s of repeating six different words using speech imagery" per recording. That is the closest earlier long-recording design.
  - Ref. 36, D'Zmura et al. (HCI 2009), is an earlier imagined-speech EEG study.
  - Neither is in the collection or named. Deng 2010 [11] is the journal successor of ref. 36's work.
- **Fix:** Add to the Appendix: "Not in the collection: target refs. 25 (Koizumi 2018, 30-s repeated speech imagery per recording, as the target describes it) and 36 (D'Zmura 2009)." The Appendix does not count toward the body length.

### 14. Minor: the same-group [concurrent] list is incomplete, and one DOI could not be confirmed
- **Location:** Appendix ("including the same group's CSCI 2022 paper [14]"); extra.json `same_group`.
- **Evidence:** Target refs. 6 and 7 are also by the same group and also from CSCI 2022-12: EEG classification for drone control, and a low-cost BCI with deep learning for brain-controlled things. They are EEG classifiers, possibly from the same headset, and the target calls them "our very recent research [6,7]". Both are [concurrent] like [14] and are not listed. The [concurrent] label on [14] is correct. Its DOI 10.1109/CSCI58124.2022.00077 has the proceedings' DOI prefix, but a web search found no landing page to confirm the suffix or the pages 401–405.
- **Fix:** Name refs. 6 and 7 as same-group [concurrent] in the Appendix and in extra.json. Confirm the [14] DOI and pages at the publisher before publishing, or drop the page range.

### 15. Minor: higher results on the same dataset are set aside without a stated reason
- **Location:** M06 `**State of the art:**`.
- **Evidence:**
  - The audit candidates include doi-10.21203-rs.3.rs-8963357-v1 (2026): "Transformer on Thinking Out Loud; LSTM 98.42, BLSTM 98.69".
  - The published M06 table's state of the art is Jahangiri 96.4% [13]: four classes, subject-specific 10-fold CV, with one class per recording run, the same block exposure as the target.
  - The review picks the at-chance nested benchmark [4]. That choice is defensible, but the line should say why the higher figures do not count.
- **Fix:** Add one clause: "higher figures on the same data (e.g. 96.4% [13]) come from block-recorded runs or non-nested selection". About +90 characters; optional if #2 and #8 free the space.

### 16. Minor: the reason for the M05 "standard" verdict is not given
- **Location:** Verdict sentence 1; M05 closing sentence.
- **Evidence:** The usual approach is 62–128 channels (28 of 50), and the target uses 8. The text implies "standard" because the "fewer sensors" claim is untested (the difference is not supported well enough to call), but it never says so. A reader may read 8 against 62–128 as a departure that should be graded.
- **Fix:** M05: "...is never tested (§2.1–§3), so the departure is not supported well enough to grade. Verdict: standard." About +60 characters; cover it with the #2 and #8 cuts.

### 17. Minor: unclear next-step item, and an unlabelled description of ref. 20
- **Location:** What the field needs next, second bullet ("M03, M05: perioral EMG; accuracy below 20 Hz."); first bullet of Where the claims outrun the evidence ("rests on 80.1% for four imagined tones with 64 channels (ref. 20)").
- **Evidence:** "Accuracy below 20 Hz" does not say what is to be measured. Ref. 20 is Li and Chen 2020, which is in the collection (isca-li20ma_interspeech), but its figures are given as the target describes them (§3: "Mixed visual and auditory stimuli ... 80.1%") without saying so.
- **Fix:**
  - "M03, M05: record perioral EMG and report accuracy with the band limited below 20 Hz."
  - "...(ref. 20, as the paper describes it)".
  - About +40 characters.

## Character budget
Net effect if all fixes are applied:
- Cuts: #2 (−100), #8 (−170 if deleted).
- Additions: #1 (≈0), #3 (≈0), #4 (+25), #5 (+90), #6 (≈0), #7 (+30), #9 (+60), #11 (+20), #12 (+45), #16 (+60), #17 (+40).
- Total: about +100 characters on 6,927, which goes over 7,000. Apply #15 only if further cuts are found, and trim #9 or #12 if needed. The shortest Questions bullet can also be merged.

## Counts
Major 5 (#1–#5), minor 12 (#6–#17), total 17.

# Evaluator: a language model separate from the writer

Target: Tankus, Fried & Shoham 2012, Nature Communications 3:1015, doi:10.1038/ncomms1995 (wiki doi-10.1038-ncomms1995, paper.pdf + sc_text.txt).
Date: 2026-12-02. Sources checked: target text and PDF (all sections, figure legends, reference list); Pei 2011, Brumberg 2011, Guenther 2009, Willett 2023, Khanna 2024 and Wandelt 2024 text passages in the wiki; the three topic audits, slots.json, extra.json, verdict.json, row JSON, notes.json, claims.md, make_notes.py.

Version check: the wiki source is the target article itself (version of record; received 13 Feb 2012, published 21 Aug 2012; PDF SHA-256 2b4ea0b1... matches extra.json). first_public 2012-08 gives the prior cutoff 2012-02 and the [concurrent] window 2012-02 to 2013-02, as the Appendix states.

Gate as it stands (check_review.py, run read-only): **1 FAIL, 1 WARN**. FAIL: line 29, number 40.7 traces to no notes.json entry. WARN: 26 papers read (reused tables, acceptable). Body 6,990 characters, so every fix below must cut as much as it adds. Cuts are listed under F18.

Totals: 3 major, 6 moderate, 9 minor (18 findings).

---

## F1. Major: notes.json does not match the claim table or make_notes.py, so the gate fails
- **Location:** notes.json (whole file); claims.md (all rows); check_review FAIL at body line 29.
- **Evidence:** notes.json has 54 entries, t1–t54, all from the target, with a different wording set and a field `"reader_model": "openai/gpt-6-luna"`. make_notes.py, which writes notes.json (line 100), defines the prior and state-of-the-art entries (p1–p5 Pei, b* Brumberg, kh* Khanna, wa* Wandelt, w* Willett, u* unstated). Those entries are not in the file on disk. claims.md cites ids that do not exist (b1, b2, kh2, kh6, p3, wa1, wa2, w1, w2, u1, u4). Its t-ids point at the wrong content. Examples: claim 2 (93%, 606 units) maps to t7 (handedness and ages). Claim 5 (8–12 electrodes) maps to t19/t18 (beep paradigm, vowel list). Claim 20 (P < 10^-5) maps to t7. So the 40.7 in the M12 Usual-approach line is untraced and the claim table checks nothing.
- **Fix:** Restore the make_notes.py output as notes.json, or merge its p/b/kh/wa/w/u entries into the current file. Run verify_quotes.py, then claim_table.py, then all gates. Remove the `reader_model` field, because model names must not appear in any JSON. This does not change the body.

## F2. Major: the deciding prior for M12 (Pei 2011) is described without its best-electrode selection
- **Location:** M12, Usual approach: "Pei et al. scored each of eight subjects separately, averaging 40.7% for four vowels in overt words (chance 25%) [5]".
- **Evidence:** Pei ran a separate classifier for each electrode and reported the best one. Sec. 2 says "separately for each channel ... we ranked the ECoG features using the MRMR ... We submitted the best ... features at each location to a Naive Bayes classifier". The reader's own read_fulltext quote says "For each subject, we derived a measure of classification accuracy from each electrode". Results report accuracies "for best location". So the 40.7% is the best of 48–64 single electrodes, chosen after cross-validation. That is an optimistic choice in its own right. The review's own M06 line already says "per-electrode classifiers [5]", so M06 and M12 disagree. The behind rule is still met, because the yardstick is per-participant scoring and 5 of 5 priors use it. But the best comparable work has to be described fairly.
- **Fix (length-neutral):** "Pei et al. scored each of eight subjects separately, 40.7% for four overt-word vowels at the best single electrode (chance 25%) [5]."

## F3. Major: the M06 state-of-the-art line says Brumberg and Willett differ in class count and chance, but they do not
- **Location:** M06, State of the art: "Neither the target's 93% over five vowels (chance 20%) nor the 16–21% over 38 phonemes of Brumberg et al. [2] can be ranked against it: class count and chance differ."
- **Evidence:** Brumberg's Abstract gives "38 American English phonemes ... averaged between 16 and 21% overall accuracy (chance-level is 1/38 or 2.6%)". Willett has 39 phonemes, about 2.6% chance (the review's own inference). Class count and chance are almost the same, so this pair is the most like-for-like one in the review. The conditions that differ are the sensor (one Neurotrophic Electrode, 31 spike clusters, versus 6v Utah arrays), the participant (locked-in, no overt movement, versus ALS with attempted speech) and the classifier (LDA/SVM/FDA versus naive Bayes on 1 s). Both studies are offline and single-participant.
- **Fix:** "The target's 93% over five vowels (chance 20%) cannot be ranked against it; Brumberg et al. reach 16–21% over 38 phonemes at the same 2.6% chance, offline, from one electrode in a locked-in participant [2]."

## F4. Moderate: the tongue-height precedent is the authors' own citation and is broader than the review says
- **Location:** Verdict: "and Brumberg et al. had already tied intracortical phoneme classification to tongue height [2]". Also M12, last sentence.
- **Evidence:** The target already cites the precedent (§ Discussion, ref. 22): "This axis was shown to have a significant main effect on decoding from speech motor cortex units". The Verdict presents it as the reviewer's finding, which breaks the rule against presenting authors' own credits as findings. Brumberg's result is an ANOVA main effect of tongue height, tongue location and lip rounding on per-phoneme accuracy (Results, LDA and SVM). It is not a neighbourhood structure in the confusions. So "had already" overstates how close the precedent is.
- **Fix:** Verdict: "...with no null; the authors themselves cite Brumberg et al.'s tongue-height effect on per-phoneme accuracy (§ Discussion) [2]." Delete the M12 sentence "The authors credit Brumberg et al. with the tongue-height effect (§ Discussion) [2]." Net change is about −40 characters.

## F5. Moderate: the authors' consistency claim for the vowel ordering is not credited
- **Location:** M12, evidence paragraph: "...a random match has probability about 8% (inference), and no null is reported."
- **Evidence:** The arithmetic is right and is marked as the reviewer's estimate. Five items on an undirected cycle have (5−1)!/2 = 12 orders, and 1/12 = 8.3%. The IPA cycle i–e–a–o–u matches the paper's a, e, i, u, o with the u–i corner. But the authors report that the ordering "is consistent across different neuronal subpopulations (Fig. 3b and Supplementary Fig. S4)" (§ Results), and the review leaves this out. Those subpopulations are drawn from the same pooled units and sessions, so they are not independent replications. That point belongs in the review, after the authors' claim has been credited.
- **Fix:** Replace "and no null is reported" with "; the consistency across subpopulations (Fig. 3b) reuses the same units, and no null is reported."

## F6. Moderate: the authors' concession is paraphrased, and the motor-control quote is framed more strongly than the text
- **Location:** Where the claims outrun the evidence, "Production or hearing" bullet.
- **Evidence:** The § Results text is "owing to the inherent difficulty to distinguish between auditory- and speech-related neuronal activations, we analysed only the 606 units that did not respond to auditory stimuli". The § Discussion text is "implies previously unrecognized correlates with a hallmark of motor cortical control—broad, sinusoidal tuning, implying a role in motor control of speech production". The authors call the tuning shape a hallmark. The inference to challenge is "a role in motor control of speech production". The facts in the bullet are correct: the response window is [0, 200] ms after speech onset, and the auditory control was "another individual uttering the vowel sounds" (§ Methods).
- **Fix:** "...the exclusion used another speaker (§ Methods). The authors concede 'the inherent difficulty to distinguish between auditory- and speech-related neuronal activations' (§ Results), yet infer 'a role in motor control of speech production' (§ Discussion)." This adds about 40 characters, covered by the cuts in F18.

## F7. Moderate: the pooling difference is judged with two yardsticks across slots
- **Location:** slots.json M03 (choice "One decoder, pooled units", field "Per participant", verdict standard, note "See M12"). M05 last sentence "Standard: site and pooling are confounded (Appendix)".
- **Evidence:** M03 shows the target departing from the usual approach but marks it standard. M12 marks the same pooling behind. This breaks the check "Verdict follows the rule in the slots and the text". The M05 sentence cites the Appendix for the confound, but the Appendix says nothing about it. The confound comes from § Methods ("Sorted units ... recorded in different sessions are treated as different").
- **Fix:** M03: set field to "Decoder per study" (or the target's own trial-level fit), or keep it and change the note to "Pooling judged under M12", so the cell does not show an unexplained standard departure. M05: change "(Appendix)" to "(§ Methods)".

## F8. Moderate: the M12 behind verdict does not say that three of the five priors have one participant
- **Location:** M12, "Behind; best comparable work: Pei et al. [[5]]".
- **Evidence:** Guenther 2009, Kellis 2010 and Brumberg 2011 each report one participant, and Guenther and Brumberg report the same one. Pei is the only prior with per-participant results across several subjects. Leuthardt 2011 is online cursor control rather than vowel or phoneme classification. So at least three comparable vowel or phoneme decoders exist (Guenther, Brumberg, Pei), and the rule is met. But the priors do not have the target's 11-patient breadth, and the review should say how the rule is met.
- **Fix:** "Behind; best comparable work: Pei et al. [[5]], the only prior with several participants scored separately."

## F9. Moderate: the M05 absence count has no full-text step
- **Location:** M05: "sorted medial-frontal and temporal units as decoder input were (0 of 5 priors, Appendix)". Appendix M05 entry.
- **Evidence:** The M05 audit's fulltext_pattern is the hand-knob / dorsal-motor pattern from another review, and its 30-snippet recall_sample tests that design. No microwire, depth-electrode or single-unit speech pattern was run over the whole wiki, as the rules require for absence claims. The M12 and M06 audits have fulltext_pattern = null. The verdict is standard, so it does not change. The gap is in the support for the absence wording.
- **Fix:** Run `--fulltext-pattern '(microwire|depth electrode|single[- ]unit|single neuron)[^.]{0,200}(speech|vowel|phonem|syllab)'` with the prior cutoff, read the snippets, and report the count in the Appendix M05 entry. The body does not change.

## F10. Minor: the description of the P-value's dependence is inexact
- **Location:** M12: "treating overlapping folds as independent (§ Results)".
- **Evidence:** In sixfold cross-validation the test folds are disjoint. What the six accuracies share is training data. The quoted test is right: "P < 10 − 5, one-sided one-sample t-test, n = 6 cross-validation runs".
- **Fix:** "treating six folds that share training data as independent (§ Results)" (+10 characters).

## F11. Minor: Wandelt's vocabulary
- **Location:** M12, State of the art: "decode eight internally spoken words".
- **Evidence:** Wandelt, Abstract: "six words and two pseudowords". The 79%, 23%, online and chance 12.5% are correct, and "79% and 23%" is an exact quote.
- **Fix:** "decode six words and two pseudowords spoken internally" (+20 characters).

## F12. Minor: the BMI application is hedged by the authors
- **Location:** Verdict, last sentence: "the BMI claim for paralysed people (Abstract) rests on overt vowels from patients who speak".
- **Evidence:** The Abstract says "could be applied in the development of brain–machine interfaces". The Discussion says "may have implications for restoring speech faculties". The point stands, but the authors' hedge should be credited.
- **Fix:** "the BMI application the authors propose (Abstract: 'could be applied') rests on overt vowels from patients who speak."

## F13. Minor: one prior decoder outside the ledger, and recall figures not recorded for this review
- **Location:** Appendix, prior population and known-item recall.
- **Evidence:**
  - The prior population was checked against the target's reference list. Formisano 2008 (fMRI, perception), Pasley 2012 (online 2012-01, perception) and Sahin 2009 (no decoder) are correctly excluded. DaSalla 2009 (EEG) is out of the setting. Bouchard 2013 (no decoder) falls in the [concurrent] window. Mugler 2014 is [later].
  - Blakely et al. 2008, IEEE EMBC, classified phonemes per subject from high-density ECoG. It predates the target, is not in the wiki and is not cited by the target. Adding it would raise the per-participant count, so the M12 verdict does not change. Confirm the locator before citing it.
  - The Appendix recall statement ("4 target-cited ... recall 1.0") is in no audit. The audits' known_item_recall objects come from other reviews. M06 lists 7 seeds, including papers from 2014–2016. M12 gives seeds 5, found 5, recall 1.0, yet lists "missed": ["pmc-10589651-ffwd"], which contradicts itself.
  - The per-study first_public dates also differ between the reused tallies: Kellis 2010-09 versus 2010-10, Brumberg 2011-04 versus 2011-05, Pei 2011-06 versus 2011-07. All are before the cutoff, so nothing changes.
- **Fix:** Add a slug-keyed known-item recall (4 of 4, with seed pids) to the three audits or to extra.json. Optionally name Blakely 2008 in the Appendix as a prior decoder outside the ledger.

## F14. Minor: the same neurons may be counted twice across sessions
- **Location:** M12 evidence. Questions.
- **Evidence:** § Methods: "Sorted units (WaveClus and SUMU) recorded in different sessions are treated as different in this study". There are 14 sessions in 11 patients, so up to three patients contributed two sessions, and the same neurons may enter the 606-unit population twice. This strengthens the M12 point at no cost if it replaces a weaker clause.
- **Fix (optional):** Add "units from a patient's second session count as new (§ Methods)" to the M12 sentence that ends "...without stating how trials were aligned across patients".

## F15. Minor: the baseline-bin confound is correct and can be sharpened
- **Location:** Where the claims outrun the evidence, first bullet.
- **Evidence:** Confirmed. § Methods: "A contains the feature inputs to the decoder: spike counts of all units in a baseline bin ([−1000,0]ms relative to the beep) and in two 100-ms response bins". Utterances follow "a randomly spaced (2–3 s) beep" after one oral instruction, which makes the design blocked. So the pre-beep second falls about 1–2 s after the previous utterance of the same vowel. The input carries both block drift and carry-over of the previous response (inference).
- **Fix (optional, length-neutral):** "...a pre-beep bin is an input (§ Methods); with beeps 2–3 s apart it also holds the previous same-vowel response (inference)." Covered by the cut in F18.

## F16. Minor: location tags
- **Location:** M05 "Only 49 of 606 analysed units (8%) were speech-related ... (§ Methods)". "Labels: trials with 'ah' for 'a' (Fig. 1)".
- **Evidence:** "Overall, 8% of the analysed units (49) were speech-related" is in § Results. The 32/64 STG figure is in § Methods. The "ah" anecdote is in § Results ("Anecdotally, in the first two trials ...") and refers to Fig. 1, top row.
- **Fix:** "(§ Results, § Methods)". For the second, see F18.

## F17. Minor: non-English text and model or process words in JSON
- **Location:** all three .audit.json files; notes.json; plan.json.
- **Evidence:**
  - Each audit contains the Chinese candidate title "基于言语想象的脑机交互关键技术". It is carried over from published component tables, but it is non-English text in files that get published.
  - notes.json has `reader_model` with a model name (see F1).
  - plan.json uses the key "inherited". That is the procedure's own classification term in an unpublished file, so it is not a defect.
  - The review .md, the row JSON, slots.json, verdict.json, refs.json and the .bib contain no model names, no Japanese, and no "unscreened", "inherited" or "redrawn" wording.
- **Fix:** Drop `reader_model`. Transliterate or translate the candidate title in the audits when they are next appended.

## F18. Length budget (cuts that pay for F2–F6, F10–F12, F15)
- Delete the bullet "Labels: trials with 'ah' for 'a' (Fig. 1) are not stated as excluded." It repeats the Question "Were vowel blocks interleaved, and mispronounced trials excluded?" (about −80 characters).
- Delete the M05 method restatement "The paper reads microwires on 8–12 depth electrodes per patient, none in primary or premotor cortex (§ Methods)." The table row already gives the sensor (about −110 characters).
- Delete the M12 Brumberg sentence (F4, about −85 characters).
- The total is about −275 characters against about +200 for the fixes, so the body stays under 7,000.

---

## Checked and found correct
- Target numbers against text and figure legends: 716 recorded and 606 analysed units; 49 speech-related (8%); STG 32/64 kept; 11 patients; 14 sessions; 8–12 electrodes; 93% five-vowel accuracy, "significantly above the 20% chance level, P < 10 − 5, one-sided one-sample t-test, n = 6 cross-validation runs"; pairs up to 100% (Fig. 3a); 20% of units dropped "to increase the amount of confusions"; ordering "selected" (§ Results); cosine model a + b cos(c + i2π/5) with R² > 0.7, which is 3 parameters on 5 means and leaves 2 residual degrees of freedom (inference, correctly marked).
- Quotes are exact: "superior decoding performance and speed relative to neuron-dropping decoders"; "selected"; "to increase the amount of confusions"; "a hallmark of motor cortical control" (but see F6).
- State-of-the-art lines:
  - Khanna 2024: primary cardinal vowels, AUC 0.79 ± 0.04; 272 units; pseudopopulation across five participants; 0.48 is the phoneme chance level and is labelled as such; Neuropixels; posterior middle frontal gyrus.
  - Willett 2023: "39 phonemes with 62% accuracy", naive Bayes on 1 s of 6v activity.
  - Wandelt 2024: online 79% and 23%, chance 12.5%, per participant.
  - Conditions are named, and none is ranked against the target, except the Brumberg/Willett error in F3.
- All 11 DOIs resolve to the stated works. Journal volumes and pages are correct.
- Prior dates are all before 2012-02. The Tankus 2012 J. Neural Eng. paper is correctly [concurrent], and the Matthews 2012 thesis is [concurrent]. There is no same-group earlier speech decoder (refs. 14 and 31 are visuomotor and spike-sorting work).

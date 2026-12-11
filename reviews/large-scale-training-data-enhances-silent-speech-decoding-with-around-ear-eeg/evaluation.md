Evaluator: a language model separate from the writer

# Evaluation: Large-scale training data enhances silent speech decoding with around-ear EEG (doi-10.1088-1741-2552-ae54d0)

Files evaluated: `<slug>.md`, `verdict.json`, `<slug>.slots.json`, `<slug>.json`, `extra.json`, both audits, `claims.md`, `notes.json`, `plan.json`. Target text: wiki `papers/doi-10.1088-1741-2552-ae54d0/source/text.txt` (JNE 23(2):026027, published 7 April 2026; received 24 Dec 2025). Comparators checked: wiki `arxiv-2506.13835` (Inoue 2025), `arxiv-2407.07595` (Sato 2024), `arxiv-2512.16518` (Dong poster), `doi-10.1145-3594738.3611365` (HPSpeech), `doi-10.1101-2025.08.04.668236` (Dash); the AESSI PDF (arXiv 2609.21436); the IOP page for Kaongoen 2021; abstracts and project pages for MuteIt, EarCommand, ReHEarSSE, EarSSR and Unvoiced; Crossref and arXiv metadata.

Gate rerun: check_review.py reports 0 FAIL, 0 WARN, body 6,881 characters.

**linkedin.txt:** there is no `linkedin.txt` for this paper. It is not in the work dir or in `draft-before-evaluation/`, and a search of /mnt/project-files, /home/user and the scratchpad found only `scratchpad/mebmcopy/linkedin.txt`, which belongs to the MEBM-Speech review. I could not check a post against this review.

## Findings

### 1. (major) The M05 population misses at least four earlier ear-worn silent-speech decoders, three of them with more than 21 classes, so the "usual approach" is wrong
- **Text at fault:** "Five of the six earlier ear-worn decoders of soundless or imagined speech (Appendix) use 21 classes or fewer". The same claim appears in the table ("21 classes or fewer; 6 prior decoders (5)"), in the Appendix ("Filtered population: 6 prior decoders … 21 classes or fewer in 5 of 6") and in verdict.json `basis` ("Earlier ear-worn decoders handled 21 classes or fewer except an IMU on 100 words").
- **Evidence:** papers the writer read cite earlier ear-worn decoders that the population leaves out:
  - EarCommand (Jin et al., IMWUT 6(2), July 2022, doi:10.1145/3534613), in-ear acoustic sensing: 32 word-level commands at 10.02% WER and 25 sentence-level commands at 12.33% WER, 12 users. It is cited by HPSpeech [6], by Dash [7] and by the Dong poster [11].
  - ReHEarSSE (Dong et al., CHI 2024), earbud ultrasonic ear-canal sensing of silently spelled words: 89.3% on 100 unseen words. It is cited in the Dong poster as its own baseline.
  - EarSSR (Sun et al., IEEE TMC 23(8), 2024), earphone sensing: about 93% word recognition. It is cited by Dash [7].
  - Unvoiced (Srivastava et al., SenSys 2024, doi:10.1145/3666025.3699374), earable jaw IMU with phrase-level recognition. This is the MuteIt group's follow-up.
  
  With these added, at least 4 of 10 priors exceed 21 classes (MuteIt 100, ReHEarSSE 100 unseen, EarCommand 32 + 25, EarSSR). "21 classes or fewer" therefore does not describe the usual approach. The "first 64-word vocabulary from around-ear *electrodes*" standing survives, because none of these uses electrodes. The "no impaired participant" fact also survives, since all of them tested healthy users as far as their abstracts show.
- **Fix:**
  - Add EarCommand, ReHEarSSE, EarSSR and Unvoiced to the M05 population, with first-public dates and class counts, and give the revised denominator.
  - Restate the usual approach as "healthy users only (0 of N); closed sets from 5 to 100 words, acoustic or IMU sensing in most, bioelectric in 2".
  - Fix verdict.json `basis` to match.
  - Keep "first" bounded to electrodes.
  - Mention ReHEarSSE (100 unseen words) next to MuteIt in the state-of-the-art line.

### 2. (major) The standing comparison with the group's own 95.3% leaves out the matched patient figure and the sensor difference
- **Text at fault:** Verdict sentence 1: "far below the same group's 95.3% on the same words with cap EEG plus facial EMG [[2]]". The same applies to verdict.json `prior_best` and `position`.
- **Evidence:** Inoue 2025 (wiki arxiv-2506.13835) reports "95.3 ± 2.6% for healthy controls … and 54.5% for the patient". The healthy figure comes from 8 healthy people with 63-channel EEG plus 5 bipolar EMG channels on the cheek, lips, chin and throat, with 32 runs per person.
  - For the impaired user, the matched comparison is 47.3% around-ear against 54.5% with cap plus EMG. That is a 7.2-point gap<!--calc-->, not "far below". The patient's 16 eego runs sit in the target's Cross-Device set, so this is probably the same person (the review already asks this).
  - The healthy contrast pairs different participants (8 against 24), a different per-person data volume, and EMG electrodes placed directly on the articulators. The gap therefore measures sensor placement as much as the around-ear device. It is a cross-sensor reference, not the "best prior result under the same task, data and split".
- **Fix:**
  - Rewrite sentence 1 as: "… 56.6% for 24 healthy users and 47.3% for one user with incomplete locked-in syndrome, against the same group's 95.3% (8 healthy users) and 54.5% (one patient) on the same 64 words with cap EEG plus five facial EMG channels on the articulators [2]; no earlier around-ear electrode result exists on this vocabulary."
  - Put both numbers in `prior_best`.
  - Label the cap figure as a different-sensor reference, not a matched prior.

### 3. (major) The "title claim is the weakest part" reading picks the one non-significant step and leaves out the significant ones
- **Text at fault:** "The title claim is the weakest part: the 226 h of cap EEG, EMG and open-vocabulary speech added to the around-ear data raise healthy accuracy by 3.5 points at p < 0.1<!--calc-->." The same applies to `short` ("the extra hundreds of hours add only 3.5 points").
- **Evidence:**
  - The 3.5-point figure is read correctly: Cross-Task 56.6% against cEEGrid-Extended 53.1%, "marginally significant … (p < 0.1, two-sided t-test with Bonferroni correction)" (Sec. 3.1.1). The 226 h is also correct: 15.1 + 1.0 + 209.9 = 226.0<!--calc-->.
  - The same 226 h gives the LIS participant 43.0% → 47.3% (+4.3<!--calc-->), "significantly higher … (p < 0.05 …)" (Sec. 3.1.2).
  - On the new chemical-term vocabulary, Cross-Task pretraining beats cEEGrid-Extended pretraining at 63.5% against 58.5% (+5.0<!--calc-->, p < 0.01, N = 9) (Sec. 3.5).
  - The title's "large-scale" also covers the whole progression from 2.2% to 56.6% (Sec. 4.1), not only the last 226 h.
  - The review's real points still hold: the matched-volume control does not separate volume from electrode type, the healthy step is only a trend, and the LIS and new-vocabulary tests rest on one person or nine people. But as written, the Verdict and `short` misstate how much support the title claim has.
- **Fix:** "The heterogeneous 226 h add 3.5 points for healthy users (p < 0.1), 4.3 for the patient (p < 0.05, 17 test runs from one person) and 5.0 on a new vocabulary (p < 0.01, nine users) (Secs. 3.1, 3.5); the authors' own matched-volume control shows the gain is not volume alone (Sec. 3.1.2, 4.1)." Make the same change in `short`.

### 4. (minor) The run-spread argument mixes between-participant confidence intervals with paired differences
- **Text at fault:** "the 1.0- and 3.5-point steps sit inside participant 95% intervals of ±14.4 (Sec. 3.1.1), so the heterogeneity benefit for healthy users is not established."
- **Evidence:** The ±14.4 is the 95% CI of the mean across 24 participants, whose accuracies range widely. The paper's tests are paired across participants (Fig. 3 caption: "two-sided paired t-tests"), so overlapping marginal CIs say nothing about a paired difference. The trend-level p < 0.1 is the correct evidence. The 1.0 step (to Cross-Device) is not tested at all. The section earlier calls the increments "1.0 and then 2.5", so "1.0- and 3.5-point steps" is inconsistent.
- **Fix:** "The 1.0-point Cross-Device step is untested and the cumulative 3.5-point Cross-Task gain is a trend (p < 0.1, paired, Bonferroni); with no repeated training runs (Sec. 2.5), seed variance cannot be ruled out." Drop the CI comparison.

### 5. (minor) The M05 `ahead` is defensible but under-specified on repetition, and it rewards population more than the sensor
- **Text at fault:** "That first demonstration makes M05 ahead; one patient is a limitation the authors state (Sec. 4.7)."
- **Evidence from my counterexample hunt:**
  - I found no earlier ear-worn speech decoder with an impaired user. This covers the six listed priors, the four in Finding 1, ear-EEG imagined-speech work (Kaongoen 2021), and a web search for earable or ear-EEG work with ALS, dysarthria, laryngectomy or locked-in users.
  - The concurrent AESSI and Dong poster have healthy users only. AESSI explicitly credits the target with the first around-ear online demonstration with an incomplete-LIS participant (AESSI Sec. 2).
  - So "ahead", judged against prior work only, holds.
- **What is missing:** the rules ask a single-participant first to name its repetition. Here that is three online sessions on separate days plus 17 day-separated offline test subsets, and the review does not say so. The cEEGrid hardware itself has existed since 2015 (target ref [13]). The "first" is about who used the device, which should be said plainly.
- **Fix:** add "repeated over three online days and 17 day-separated offline test runs (Secs. 3.1.2, 3.6)" and "the array itself is off the shelf; the advance is its use by an impaired user".

### 6. (minor) The MuteIt and Kaongoen 2021 values come from abstracts, but the JSON records them as read in full, and MuteIt's deciding conditions are missing
- **Text at fault:**
  - `extra.json` `papers_read_fulltext` lists doi-10.1145-3550281 and doi-10.1088-1741-2552-abd10e.
  - In the M05 audit both are `in_collection: false`, with the quotes taken from the "Abstract".
  - The state-of-the-art line reads "MuteIt (2022), an earable jaw IMU, 94.8% mean word accuracy on 100 unvoiced command words over 20 subjects, noise-free [8]".
- **Evidence:**
  - Both sets of numbers are right. For Kaongoen, the IOP page gives 10 subjects, four imagined commands ("Left", "Right", "Forward", "Go back") plus rest, and 38.2% against 20% chance. For MuteIt, the abstract gives 100 command words, 20 subjects and 94.8% noise-free.
  - MuteIt rebuilds words from phonemes with a bi-directional particle filter. Its abstract does not say whether the accuracy is per user or cross-user, or how much enrolment data was used. Those are the conditions that decide the comparison.
  - The paper sits outside the collection, so the "best of the setting" claim rests on an abstract.
- **Fix:**
  - Move both IDs from `papers_read_fulltext` to a separate list of priors taken from their abstracts, or read the MuteIt PDF (people.cs.umass.edu/~phuc/papers/MuteIt_UbiComp22.pdf) and state its train/test protocol.
  - Add the protocol to the state-of-the-art cell, or else hedge it to "reported".

### 7. (minor) The M03 state-of-the-art line leaves out the conditions behind the Sato 48%
- **Text at fault:** "within one participant, 175 h of EEG gave 48% top-1 on open-vocabulary segments (2024) [10]"
- **Evidence:** Sato 2024: "top-1 accuracy of 48% on the 512-phrase classification task under open vocabulary conditions", zero-shot speech-segment classification from one participant reading aloud. It is a different task and a different speech mode. Under the rules the M03 state-of-the-art cell (95.3%, cap EEG plus EMG) is also a cross-sensor figure, not the same condition.
- **Fix:** write "48% top-1 among 512 candidate segments, zero-shot, overt speech, one participant". In the table cell write "95.3% (cap EEG plus 5 facial EMG; different sensor)", or "–".

### 8. (minor) Later evidence on the target's own decoder is left out, and `standing.today` is null
- **Text at fault:** `verdict.json` "today": null; "no later around-ear result on this vocabulary exists (Appendix)".
- **Evidence:** AESSI (arXiv 2609.21436, September 2026, labelled concurrent because it is within six months) reimplemented the target's decoder ("InoueNet") on its 18-channel cEEGrid cross-day 25-sentence task. InoueNet reached 30.87%, against 92.24% for AESSI and 41.67% for ATCNet (AESSI Sec. 4.1, Table 4). The task differs, but this is the only head-to-head with the target's decoder.
- **Fix:** fill `today` with "No later 64-word around-ear result; on a concurrent 25-sentence cross-day cEEGrid task the target's decoder, reimplemented, scored 30.87% against 92.24% [9]". Add one clause to the M05 state-of-the-art line.

### 9. (minor) The M03 baseline-strength inference is stated as fact, and the 70.1% is not a like-for-like contrast
- **Text at fault:** "The 2.2% baseline is the full conformer trained on one person's 8 runs, about 512 trials<!--calc-->, while an earlier own-data model reached 70.1% with cap sensors [2], so the rise measures this decoder's data needs more than the value of pooling."
- **Evidence:** In Inoue 2025, 70.1% came from cap EEG plus 5 articulator EMG channels and 16 silent plus 16 vocalized runs per person. That is four times the runs and a different sensor, so it cannot show that a better per-user model was possible on 8 cEEGrid runs. "Label-matched" is also the wrong term, since the labels are identical.
- **Fix:** "The 2.2% baseline trains the full conformer on 512 trials from one person; no compact per-user baseline is reported, so part of the rise may reflect this decoder's data needs rather than pooling (inference; the group's own cap-plus-EMG model reached 70.1% from four times as many runs [2])." Use plain wording rather than the banned "(inference)" tag, for example "this suggests".

### 10. (minor) The authors' own "first" claim and scaling claim are not credited
- **Text at fault:** the M03 section.
- **Evidence:** Sec. 4.1: "our findings demonstrate, to our knowledge for the first time, a clear data–performance scaling relationship for SSD using an around-ear EEG device." The review argues against this claim without quoting it.
- **Fix:** quote it in M03 and say which part holds (the within-cEEGrid pooling steps) and which does not (the heterogeneity step for healthy users).

### 11. (minor) The cEEGrid-Extended step is described incompletely
- **Text at fault:** "Adding the same people's vocalized runs and 247 more silent runs lifts healthy accuracy from 40.6% to 53.1%".
- **Evidence:** The 40.6% model used the 192 healthy Core runs (Sec. 3.1.1). cEEGrid-Extended = the full Core set, including the LIS participant's 136 attempted runs, plus 247 silent runs plus 381 vocalized runs (Table 1). So the step also adds the patient's around-ear data, and 189 of the vocalized runs come from only three people.
- **Fix:** "Adding 381 vocalized runs, 247 more silent runs (five people) and the patient's 136 attempted runs lifts …".

### 12. (minor) Wrong venue for reference [11]
- **Text at fault:** "Poster: Recognizing Hidden-in-the-Ear Private Key … *arXiv preprint*, 2025."
- **Evidence:** The PDF header reads "UbiComp Companion '25, October 12–16, 2025, Espoo, Finland". First public is therefore October 2025, about six months before the target. It is still within the concurrent window, but only just.
- **Fix:** give the venue as Adjunct Proceedings of UbiComp/ISWC 2025 (poster) and keep the arXiv link.

## Checks that passed
- **Numbers against the paper:**
  - 56.6% and 47.3% offline; 2.2%, 40.6%, 53.1% and 54.1%; 36.5%, 26.9%, 28.1% and 24.5%.
  - Online: 26.5%/49.1% (patient) and 47.2%/76.0% (healthy); drops of 14.6 and 16.9 points; 9.71 s interaction time.
  - Inference time 0.56 s (Sec. 3.6.2) against 0.62 s (Sec. 4.5). This is a real inconsistency: Sec. 3.6.2 also gives a 0.54–0.62 s range for preprocessing plus inference.
  - Regression slopes 0.041 and 0.012; 282.4 h.
  - The right-side-only EMG and the concessions in Secs. 4.6 and 4.7, both credited to the authors.
  - Chance 1/64 ≈ 1.6%.
- **Other priors:** Kaongoen 38.2% with 5 classes is confirmed. Inoue 2025 figures of 95.3%, 70.1% and 13.2% are confirmed.
- **Concurrent labels:** Dong (October 2025) and AESSI (September 2026) both fall within six months of the target's April 2026 date.
- **DOIs and arXiv ids:** all checked match their titles, venues and years, except the venue in Finding 12.
- **Format:** English only. No pipeline words before the Appendix. `short` has no slot codes. There is no M12 section. Body is 6,881 characters by the gate's count.

Count: 12 findings (3 major, 9 minor); no linkedin.txt exists for this paper.

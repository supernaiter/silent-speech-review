# Evaluation: Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition

Evaluator: a language model separate from the writer
Date: 2026-12-09
Material evaluated: the revised `<slug>.md`, `compact.md`, `claims.md`, `notes.json`, `<slug>.slots.json`, `verdict.json`, `extra.json`, `refs.json`, `<slug>.row.json`, `<slug>.plan.json` and both audits. The sources were checked against the target text in all three versions (Research Square rs-7777281/v1, arXiv 2608.27048 v1, journal text) and against the comparator texts.

Counts: 3 high, 7 medium, 7 low (17 findings).

## Checks that passed

- First public date: Research Square rs-7777281/v1 says "Posted Date: November 7th, 2025". The window labels are right. Meier et al. (arXiv v1 2025-09-26) is [concurrent]. AESSI (arXiv v1 2026-09-18) is [later]. Tang et al. (arXiv v1 2025-04-11) is prior, and so are Wand 2011 and Wand 2018.
- Change between versions: the first public version reports 94.3% (Results: "achieved the highest accuracy of 94.3% (Fig. 4c)") and a Conformer at 90.6% (Discussion). It also reports a random 1,500/300 split of 1,800 samples. The arXiv and journal texts both report 97.2 ± 1.3% (S01 97.5%, S02 98.3%, S03 95.8%) and a Conformer at 91.1%. The 3.2-point figure is right (97.5 − 94.3).
- Comparator numbers:
  - Wang et al. 2021: 92.64% on 110 words, LDA, tenfold cross-validation, four channels.
  - Manabe et al. 2003 (Eurospeech): above 95% for all three subjects on five vowels with finger-mounted electrodes pressed to the face.
  - Maier-Hein et al. 2005: 97.3% with the same electrode positions and 76.2% after repositioning, on ten English digits, non-audible.
  - Meier et al.: 68 ± 3% shuffled and 54 ± 7% leave-one-session-out on silent speech (14 points).
  - AESSI: 92.24% at chance 4.00%, and 98.0% online at least 21 days later.
  - Tang et al.: 96% on 10 words.
- Every DOI resolves to the right work: 10.1002/aisy.70440, 10.1038/s41528-021-00119-7, 10.48550/arXiv.2609.21436, 10.21437/Eurospeech.2003-524, 10.1109/ASRU.2005.1566521, 10.1109/TIM.2025.3583386, 10.1109/SENSORS59705.2025.11330464, 10.5220/0003169702950300 and 10.21437/Interspeech.2018-2318.
- Both quotes in the body are exact: "by pressing electrodes mounted on subject's fingers to his face" and "that do not require continuous facial attachment".
- Arithmetic is right: 12 × 30 = 360 against the stated N = 300, chance 1/30 = 3.3% and 1/110 = 0.9%, and 97.3 − 76.2 = 21.1.
- Rules for the new format:
  - The Verdict opens with the standing.
  - No pipeline words appear before the Appendix.
  - `<!--calc-->` marks sit inside their sentences.
  - `short` has 199 characters and no slot codes.
  - `matched` is null for every slot without an audit (M05 21/22, M12 14/22).
  - The Verdict has four sentences.
  - The body is about 6,960 characters with citation links counted as [n].
  - There is no Japanese and no model name in the md or JSON files.
- The M05 topic table is extended without changing any published key.

## Findings

### 1. High: the standing gives the journal result as the result at first release
- **Location:** Verdict sentence 1. The same error is in `verdict.json` `standing` and `position`, `extra.json` `standing`, `short`, and row `position_in_field` / `expert_take_long`.
- **Evidence:** The Verdict says "At first release (November 2025) the result was … 97.2% on 30 silent words … for three users … (94.3% in that version)". The November 2025 version reports a single result: 94.3% from "a total of 1,800 samples", with no participant count. The three-subject design (S01 with 1,800 trials, S02 and S03 with 900 each) and 97.2 ± 1.3% appear only in the 2026 versions. The review's own question ("Are S01's 1,800 samples those of the first public version") shows the writer knows this.
- **Fix:** State the standing at first public with the value of that version: 94.3% on 30 words, one 1,500/300 random split, participant count not stated. Then give 97.2% (three users) as the value in the journal version. Do not attach "three users" to the November 2025 result.

### 2. High: the standing's prior best is not the best earlier comparable result
- **Location:** Verdict sentence 1 ("level with the best earlier soft electrodes"), `standing.prior_best`, `standing.basis`, and the M05 State of the art line.
- **Evidence:**
  - The review limits the comparison to "soft electrodes". Rule 6 asks for the best prior comparable result on the task.
  - Raugas et al. 2010 (Interspeech, `isca-raugas10`) is in the review's own 22-study population. It is also listed under `read_prior` in the published M12 topic table. It reports "a mean accuracy of 95.13% over a set of nine speakers on a 65 word closed vocabulary task" in the mouthed (silent) condition (Abstract; Sec. 1).
  - Its protocol is closer to the target's than Wang 2021's: per-speaker models, with the test tokens held out from the same two sessions ("training set consisted of instances 1 and 3 from each of two recording sessions … The test set consisted of instance 2", Sec. 1). Wang 2021 uses LDA, tenfold cross-validation over 10 repetitions per word, and does not state the participant count.
  - The first-release 94.3% on 30 words is below 95.13% on 65 words. The journal's 97.2% on 30 words does not beat it on a harder vocabulary.
  - Maier-Hein et al. 2005 (Table 1, within-session, non-audible, three speakers) reach 97.3% on ten digits, the same level as the target on a smaller vocabulary.
- **Fix:** Use Raugas et al. 2010 as `prior_best`, stating vocabulary, speaker count and split on both sides, and keep Wang 2021 as the comparison among soft electrodes. Set `at_publication` from the first-public value: "below the best" for 94.3%, or justify "level with" explicitly. Rewrite `basis` to match.

### 3. High: the local M12 audit would delete published topic-table content
- **Location:** `<slug>.audit/M12-wearable-sensor-word-test-split.audit.json`.
- **Evidence:** It was compared with `silent-speech-review/components/M12/wearable-sensor-word-test-split.json` (last changed 2026-12-07 by #312 and #314, earlier by #299).
  - The published table has 36 `read_fulltext` entries. The local audit has 10, and 28 published entries are missing from it.
  - The published key `known_item_recall` is missing.
  - About 20 slug-suffixed keys from other reviews are missing, for example `filtered_population_all-weather-…`, `verdict_towards-optimizing-electrode-configurations-…`, `tally_ultrathin-crystalline-silicon-…` and `…_knowledge-distilled-ensemble-…`.
  - `tally.read_prior` differs: the published list has 10 ids, including `isca-raugas10` and `doi-10.1109-asru.2005.1566521`, and the local list has 2.
  - Publishing this file would break the append-only rule.
- **Fix:** Start again from the current published table and append only the `*_soft-active-…` keys and the new `read_fulltext` entries. The M05 audit is clean.

### 4. Medium: the target's ref. 56 is a different paper from [4]
- **Location:** M05 section: "The paper cites that work (ref. 56)". Also `notes.json` t61.
- **Evidence:**
  - The target's ref. 56 is H. Manabe, A. Hiraiwa, T. Sugimura, "Unvoiced speech recognition using EMG - mime speech recognition," CHI Extended Abstracts 2003, 794, doi:10.1145/765891.765996.
  - The review's [4] is the Eurospeech 2003 paper "Speech recognition using EMG; mime speech recognition" (10.21437/Eurospeech.2003-524).
  - Maier-Hein et al. [5] (Sec. 2) describe the CHI paper as using "ring-shaped electrodes wrapped around the thumb and two fingers … the fingers need to be pressed against the face". So the design is the one the target cites, which strengthens the M05 point, but the attribution as written is wrong.
- **Fix:** Add the CHI EA 2003 paper as its own reference, labelled as the target's citation and described through [5]. Then say: "The paper cites the CHI 2003 report of the same finger-pressed design (ref. 56) only for approaches 'that do not require continuous facial attachment' …". Keep [4] for the numbers.

### 5. Medium: an earlier finger-pressed word result from the same group is missing
- **Location:** `standing.basis` ("within the finger-pressed design it moves from vowels to words") in `verdict.json` and `extra.json`; row `delta_from_canon` ("extends it from vowels to a 30-word closed set") and `axes_moved`; the Appendix count "finger-mounted … 1".
- **Evidence:** Maier-Hein et al. [5] (Sec. 2): Manabe et al. "investigated conventional ASR techniques for the recognition of the ten Japanese digits, achieving a maximum recognition rate of 64% [9]". Their ref. [9] is Manabe & Zhang, "Multi-stream HMM for EMG-Based Speech Recognition," IEEE EMBS 2004, with the finger-ring electrodes. Finger-pressed EMG had therefore been applied to words before the target.
- **Fix:**
  - Count the 2004 paper as a same-group prior, labelled as described through [5].
  - Rewrite the basis as "from ten digits at 64% (2004) to 30 words".
  - Decide explicitly whether this result-level gain within the finger-pressed design earns `ahead` under rule (b) or (c), or why it does not. The vocabulary and protocol differ, so `standard` can stand, but the review must say why.

### 6. Medium: the claim that M12 undoes is paraphrased, not quoted
- **Location:** Verdict sentence 4 and the M12 section ("conclude the network learned to accommodate it").
- **Evidence:** The exact text (Discussion) is: "Because the training data were collected under these natural, non-standardized contact conditions, the DNN implicitly learned to accommodate variability associated with fingertip-based electrode placement." The rules require claims to be quoted in full.
- **Fix:** Quote the sentence once, in the M12 section or the Verdict.

### 7. Medium: the review asserts shared placements but also asks whether they were shared
- **Location:** M12 section ("a split sharing placements between train and test does not test") and Verdict sentence 4, compared with Questions bullet 2 ("Did the fingers leave the face between trials").
- **Evidence:** The paper states only "Participants repeated a cycle of 1 s of rest followed by 1 s of silent speech" (Results). Nothing groups the split by press or session. The conclusion still fails, because no test uses placements absent from training. But "sharing placements" is stated as a fact the review itself is unsure of.
- **Fix:** Base the sentence on the 1 s rest / 1 s speech cycle and on the absence of any grouping by press or session. For example: "no split separates presses or sessions, so the claim is untested". Keep M12 `behind`.

### 8. Medium: the authors' statement on augmentation is missing
- **Location:** "Where the claims outrun the evidence", bullet 3 ("a split after augmentation would put jittered copies of test trials in training").
- **Evidence:** Methods: "Augmentation was applied only to the training sets, while test sets consisted of unaugmented recordings." `notes.json` already records "tests are described as unaugmented".
- **Fix:** Report the authors' statement first. Then give the inconsistency that makes the order uncheckable: 12 per class × 30 = 360 test trials, against 900 raw trials for S02 and S03, where 20% would be 180, or 6 per class<!--calc-->.

### 9. Medium: the Appendix says three papers were read in full, but the reading log says abstracts
- **Location:** Appendix M12, "Read in full: [5], [8], [9], [3], [7]", and `extra.json` `papers_read_fulltext`, compared with `verification_status.reading`.
- **Evidence:** The reading log says "Wand and Schultz 2011 Abstract; Wand et al. 2018 Abstract; Maier-Hein et al. 2005 Abstract and Sec. 3.1". The 97.3% value is in Maier-Hein's Table 1 (Sec. 4.1).
- **Fix:** Either read the session sections of [8] and [9], or list them as cited examples rather than read in full. Maier-Hein, the deciding prior, is read and named, so the `behind` rule still holds.

### 10. Medium: the drop from repositioning is shown without the recovery or relative change
- **Location:** M12 section: "21.1 points lost from a start equal to this paper's<!--calc-->".
- **Evidence:**
  - Maier-Hein's Abstract also reports "By applying our adaptation methods we manage to restore the recognition rates to 87.1%".
  - Their starting point is ten digits with seven channels and a push-to-talk button. The target's is 30 words with four channels. The two accuracies are equal, but the conditions are not.
  - The skill asks for relative as well as absolute change.
- **Fix:** Add 87.1% after adaptation and the relative loss of 21.7%<!--calc-->. Replace "a start equal to this paper's" with "a similar starting accuracy on ten digits".

### 11. Low: wrong location for the Conformer value
- **Location:** Claims bullet 2: "91.1% for the Conformer (Supplementary Table 3)".
- **Evidence:** The 91.1% Conformer value is in Supplementary Fig. 14 ("The Conformer and DNN models achieved classification accuracies of 91.1% and 97.2%") and in the Discussion. Supplementary Table 3 covers the DNN models only.
- **Fix:** Change the location to Supplementary Fig. 14.

### 12. Low: one count has no denominator
- **Location:** M12 section and Appendix: "three earlier EMG recognizers test after re-attachment".
- **Evidence:** The widened population (surface-EMG recognizers of any output) has no size, so "three" has no denominator.
- **Fix:** Give N for the widened population, or call the three named examples rather than a count.

### 13. Low: process notes in published text and JSON
- **Location and evidence:**
  - Reference [1], "Read as arXiv v1 (accepted manuscript)". This appears in the md, `refs.json`, `<slug>.json` and `<slug>.refs.json`, and is a note on which version was read.
  - Appendix "(pattern match, passages read)", twice, and `slots.json` `matched_tier` "pattern match (passages read), unique studies".
  - The Appendix aside "(the finger-pressed and tattoo-like designs fall outside the topic pattern, hence the population above)".
  - Row `review_confidence` "High for the reported full-text study". "full text" is on the banned list.
  - `verification_status.reading`, a reading log.
  - Not published: `plan.json` `design_field` "… from the passages read".
- **Fix:** Drop the version-read note from reference [1]: keep "first public as Research Square preprint rs-7777281/v1 (2025-11-07)". Use the tier label alone. Remove the aside. Replace "full-text study" with "reported study". Move the reading log out of published JSON.

### 14. Low: the Appendix hides where the 22-study population came from
- **Location:** Appendix M05: "Population 22 unique studies (pattern match …)".
- **Evidence:** The audit's `filtered_population` says the first 16 members come from the topic table `conformal-facial-emg-electrodes-for-silent-speech` (cutoff 2021-02), plus six studies added for 2021-02 to 2025-04. That is not a match over the whole collection, and the M05 topic pattern does not find Manabe 2003 or Wang 2021.
- **Fix:** Name the source topic table and the rule used to add the six studies. Label the tier the way it was actually produced.

### 15. Low: "today" mixes signals and leaves out the paper's own protocol
- **Location:** Verdict sentence 1 and `standing.today`.
- **Evidence:** AESSI calls itself "around-ear mixed electrophysiology" (keywords) and decodes 25 Mandarin sentences. The standing's task line says "from surface EMG". No "today" value is given for the target's own protocol (per-user, test trials from the same recordings).
- **Fix:** Name the signal ("around-ear mixed electrophysiology"). Add one clause saying whether any later result beats 97.2% on a per-user closed-set silent EMG task with test trials from the same recordings, or that none does.

### 16. Low: the M05 State of the art line names no later work
- **Location:** M05 **State of the art:** line and the M05 table cell.
- **Evidence:** The rule asks for the best work now, later work included. Both cited results are prior (2021 and 2025-04). The audit lists later candidates: AESSI (around-ear, 2026) and a 2026 textile scarf at 98.7% on five phrases.
- **Fix:** Name the best later comparable sensor result, or state that no later one is comparable.

### 17. Low: the body is at the length cap
- **Location:** The body overall.
- **Evidence:** About 6,960 of 7,000 characters. Rule 11 says the cap is not a target.
- **Fix:** Fixes 1, 2, 4 and 5 add text. Make room by tightening the M05 engineering sentence and the claims bullets rather than going over 7,000.

## Verdicts

- **M05 standard:** supported. The design predates the target: Manabe 2003 Eurospeech (read), the CHI 2003 report the target cites as ref. 56, and digits in 2004 (both described through [5]). Findings 4 and 5 change the wording and the counts, not the verdict, unless the writer decides finding 5 earns `ahead`.
- **M12 behind (best comparable work):** supported. The deciding prior, Maier-Hein 2005, is read and named. The conclusion it undoes is named but must be quoted exactly (finding 6), and its wording needs the evidence fixes in findings 7, 9 and 10.
- **Standing:** must be revised (findings 1 and 2).

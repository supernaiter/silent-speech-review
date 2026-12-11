Evaluator: a language model separate from the writer

Review evaluated: an-optimal-set-of-flesh-points-on-tongue-and-lips-for-speech-movement-classification.md (with verdict.json, slots.json, <slug>.json, the M05 audit, claims.md, notes.json, plan.json), 2026-12-11.
Target checked against the wiki article text (PMC4867928, the journal article itself: title, four authors incl. Rong, Received 2014-04-24, Accepted 2015-08-07; PubMed entrez 2015-11-14, Crossref record created 2015-11-13, so first public 2015-11 is right). Deciding works checked at their source passages: Wang et al. 2012 Interspeech (isca-wang12e-wholeword), Wang, Katz & Campbell 2014 (isca-wang14b_interspeech), Newman et al. 2010 (isca-newman10_avsp), Wang, Hahm & Mau 2015 (doi-10.18653-v1-w15-5114), Sridhar 2010, Deng 2014. All nine DOIs checked against Crossref. check_review.py reruns at 0 FAIL / 0 WARN (body 6,660 by the script's count).

## Findings

1. **major: standing label contradicts its own numbers.**
   Text: Verdict sentence 1, "level with the group's earlier six-sensor 93.71% from ten speakers [2] once the paper's own six-sensor 94.76% is the yardstick"; verdict.json `standing.at_publication: "level with the best"`, `basis`: "the higher four-sensor figure reflects a set chosen and tested on the same data rather than a new best on a matched protocol".
   Evidence: the prior is matched. Wang 2012 (Sec. 3-4) uses the same 25-word Harvard PB list, the same six midline sensors, y/z only, per-speaker leave-one-out with one 25-word sequence held out, and reports 93.71% as presegmented classification accuracy. The speakers are the same lab's (2012: ten female speakers; here 11 for words, 5,900 vs 5,500 samples), so the speaker sets largely overlap. The headline 96.88% is 3.17 points higher<!--calc-->. Within the paper, the four-sensor set beats the six-sensor set (94.76%) with a significance mark (Table 2, p < .05). The basis says the set was "chosen and tested on the same data", but by the paper's own account it was fixed in advance from the ICASSP 2013 report, which covered about a quarter of the data (Results; Acknowledgments). That is at most partial overlap, which the Verdict's final sentence already says ("part of the same data"). The review also calls the result "the best-supported tongue and lip subset result of its time". Choosing the six-sensor number as the yardstick drops the headline.
   Fix: set `at_publication` to "new best", with prior_best 93.71% [2] on the same 25-word list and largely overlapping speakers, and record the confounds in `basis`: no repeated runs, the 2012 study filtered at 10 Hz against 20 Hz here, and the set was fixed from about a quarter of the same corpus. Rewrite Verdict sentence 1 to match. Under SKILL step 4 ("a paper whose headline was the best of its time has at least one ahead component"), the gain is carried by M05 (dropping T2/T3), so M05 becomes `ahead` under rule (b) on the 25-word result. The prose should still say the subset-comparison design itself was not new (see 2). The alternative is to keep "level" with an explicit reason why a 3.2-point lead on the same list and lab is not a lead. As written, the sentence gives no such reason.

2. **major: the "first" claim does not fail against the works named. The real precursor is the group's own ICASSP 2013 report, which the review mischaracterises.**
   Text: Verdict, "the claim to be the first empirical choice of sensor number and location (Discussion) fails against Newman et al., who removed MOCHA-TIMIT coils one at a time [4], the group's own 2014 report of the same set [5], and surface-EMG subset searches [6], [7]"; M05, "Three of the 15 earlier studies chose sensors by decoding accuracy"; audit candidate `cited:wang-green-samal-2013-icassp`, "single sensors on about a quarter of the target data".
   Evidence:
   - The target's claim is "the first to empirically determine an optimal number of sensors and sensor locations that can be used for classification studies of speech movements".
   - Newman 2010 removed sensors cumulatively from back to front only. It chose no set and says so: "we only considered removing the sensors one at a time from the back of the mouth forwards. Different combinations of sensors could be tested to determine the most useful set overall" (Sec. 5). So Newman shows that subset comparison by accuracy existed, not that an optimal set had been determined.
   - The EMG studies [6], [7] select muscle-signal channels, not speech-movement flesh points, so they fall outside the claim's own scope. They are fair cross-signal context but cannot falsify it.
   - Wang 2014 [5] does not establish the set independently. Its Abstract says the set "has been found" and its Introduction attributes it to its ref. [12] (Wang, Green & Samal, ICASSP 2013): "the optimal set consisting of sensors along the tongue midline (i.e., tongue tip, tongue body back, upper lip, and lower lip [12])". It also says that study classified "from the data of individual or combined articulators". So ICASSP 2013 already compared combinations and reported this very set, on about a quarter of the present data (target Acknowledgments).
   - The audit therefore understates ICASSP 2013 as "single sensors". The reading budget for [5] ("Abstract" only, Appendix) missed the passage that decides this.
   Fix: (a) rewrite the Verdict clause. Subset comparison by decoding accuracy was not new: Newman 2010 used nested removal on MOCHA-TIMIT, and EMG work did exhaustive or mutual-information searches. The four-sensor set itself was first reported in the group's ICASSP 2013 paper on a quarter of these data (Acknowledgments; attribution in [5], Sec. 1). The "first" claim therefore holds against independent work only in the narrow sense that no earlier point-tracking study chose a set. (b) Replace "chose sensors" with "compared sensor subsets". (c) Reclassify the ICASSP 2013 entry from [5]'s description: individual and combined articulators, the same set found. Either merge it with the target as an earlier partial report of the same experiment, per the dedupe rule (population then 14, usual design 12 of 14, subset comparison 2 of 14), or keep it with an explicit justification in the Appendix. (d) Read [5] Sec. 1 and 4.2 and cite them. M05 `standard` on design grounds still holds after this fix, because Newman 2010 is a prior with the topic design. But see finding 1 for the result route.

3. **minor: the concurrent continuous test contradicts "extra sensors do not help", and the review leaves this out.**
   Text: M05 State of the art, "reached 38.2% and 36.5% phoneme error rate for its two speakers and did not test alternatives of equal size [9]"; and the target's Limitations sentence, which says [9] "confirmed this four-sensor sensor set is also optimal for continuous silent speech recognition".
   Evidence: in [9]'s table comparing {TT, TD, UL, LL} with {TT, TB, TD, UL, LL}, DNN-HMM on EMA alone gives 38.24 against 35.20 (female) and 36.46 against 34.74 (male) PER. Adding the tongue-blade coil lowered PER by 3.04 and 1.72 points with the better model. The authors judge this not significant.
   Fix: add one sentence to the State of the art line or to "Where the claims outrun the evidence". In the concurrent continuous test the five-coil set was 1.7-3.0 PER points better than the four-coil set with DNN-HMM [9]. So the target's citation of [9] as confirming optimality rests on non-significance in two speakers, not on parity. Add the entry to notes.json.

4. **minor: the M05 note and Usual approach mix "fixed set" with "chose sensors".**
   Text: slots.json M05 `note`, "Subsets compared earlier by [@newman2010limitations] and [@wang2014contribution]." It does not name the ICASSP 2013 report, which is the actual origin of the set (finding 2).
   Fix: "Subsets compared earlier by Newman 2010 (nested removal) and the group's 2013-2014 reports, which already named this set".

5. **minor: the "standard" verdict text is inconsistent with the Verdict's praise.**
   Text: Verdict, "the best-supported tongue and lip subset result of its time", next to "is standard", with M05 ending "The design is not new; the gain is 13 speakers against 2 and 6. Verdict: standard."
   Evidence: SKILL step 4 says a component that departs from the usual design (here 12 of 15 do not compare subsets) and is the best-supported of its time is not `standard` by default. Either the result route (finding 1) makes it `ahead`, or the sentence should be cut.
   Fix: align with whatever finding 1 resolves. If M05 stays `standard`, delete "the best-supported ... of its time" and say why the departure from the usual approach is still standard: the minority design already existed in Newman 2010 and in the group's own 2013 report.

6. **minor: the standing comparison omits conditions that decide it.**
   Text: verdict.json `standing.task` and Verdict sentence 1.
   Evidence: the 2012 prior used ten female speakers and a 10 Hz low-pass filter (Sec. 3). The target uses 11 word speakers and a 20 Hz filter for words (Data Preprocessing). Neither is in notes.json.
   Fix: add these as notes entries from [2] Sec. 3 and name them in `basis`.

7. **minor: `short` does not lead with standing against prior work.**
   Text: "Four tongue and lip sensors matched six for EMA speech classification (96.88% on 25 words), but ...".
   Evidence: rule 9 and SKILL step 5 require the standing first. "matched six" compares the paper with itself.
   Fix, for example: "Best 25-word EMA classification of its time (96.88% vs 93.71% earlier) with four tongue and lip sensors, but subset tests existed since 2010 and the table does not show the set is minimal." Count the characters against the 200 limit.

8. **minor: row fields wrong or empty.**
   Text: <slug>.json `en`: `"speaker": "Not stated"`, `"session": "Not stated"`, `"mode": "Not stated"`, with `task`, `vocabulary`, `key_result` and `limitations` all empty.
   Evidence: the paper states these. Speakers: 13 healthy native English speakers, models per speaker, accuracies averaged. Session: one session per talker (Participants). Mode: audible speech at habitual rate and intensity (Procedure). Vocabulary: 8 vowels, 11 consonants, 25 words, 11 or 12 phrases.
   Fix: fill them from notes t15-t17 and t2, or drop them, as the row schema allows.

9. **minor: the body sits at the cap.**
   Text: body 6,975 characters with citations collapsed to [n] (check_review.py counts 6,660).
   Evidence: rule 11 says the cap is not a target.
   Fix: the rewrites in 1-3 should replace text, not add to it. For example, cut the duplicated restatement of Table 2 in the first "Where the claims outrun" bullet to the two unmarked cells that matter.

10. **minor: Question 4 misses the ambiguous citation behind the hypothesis.**
    Text: Questions for the authors.
    Evidence: the hypothesis passage (Results) cites "Wang, Samal, & Green, 2013" for T1 being best in "consonant and word classification". No such 2013 entry is in the reference list; the 2013 entry there is Wang, Green & Samal (ICASSP, phonemes). Whether word data informed the choice of A decides how much of the 25-word result was seen before testing.
    Fix: add the question, "Which 2013 study, and which data (phonemes only, or also words), was the four-sensor hypothesis taken from?"

## Checks that passed

- Numbers against the paper:
  - Table 2: 96.88, 94.76, 91.67, 91.8, 91.37, 91.26, 90.33, 96.42, 94.83, 95.90 vs 95.08 with p < .05, and the significance marks described.
  - Counts: 13 speakers, 13,235 samples, AG500 for 11 and Wave for 2, 200/100 Hz, 11 phrases listed against 3,012/251 = 12, 16 of 63 subsets (14 Table 2 rows plus T2 and T3 from Table 1).
  - Quotes in notes.json t1-t32 all match the source.
- Prior works: Newman 45% to 12%, chance 2.25%, two speakers; Sridhar 80.6 vs 79.6; Deng 15.2% WER and 4 points absolute; [9] 38.2 / 36.5 PER; Kim 2017 quote. All correct.
- Chronology: Newman (AVSP 2010), ICASSP 2013, Wang Samal & Green SLPAT (June 2014) and Wang Katz & Campbell (Interspeech, Sept 2014) are all prior to 2015-11. [9] (SLPAT, Sept 2015) is correctly [concurrent]. Kim 2017 is correctly [later]. No later decoder in the collection reports the 25-word list, so "today" is right.
- Citations: all DOIs resolve to the stated titles, years and venues. Two wiki manifests carry wrong DOIs (isca-wang12e_interspeech 2012-373; isca-sridhar10_interspeech 2010-100), but the review uses the correct 2012-318 and 2010-377. [8] "5th Workshop" is right; the target's own reference list says "4th". Minor omission: [3] has no page range (2323-2336).
- Format: English only. No pipeline words before the Appendix. M12 has no section. SOTA cells are "–" where no same-task result exists. Verdict has 5 sentences.
- The writer's own notes.json (no prep) captured the target correctly: authors including Rong (the manifest omits him), first public, Table 1 and 2 values, the authors' caveats with their locations, and the unstated items. Gaps: it misses [5]'s attribution of the set to ICASSP 2013 and its "individual or combined articulators" design (finding 2), [9]'s four-against-five-coil table (finding 3), and the 2012 speaker and filter conditions (finding 6).

Count: 10 findings (2 major, 8 minor).

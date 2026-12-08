# Evaluator: a language model separate from the writer

Review: Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface (Hueber et al., Interspeech 2009, doi:10.21437/Interspeech.2009-226).
Date: 2026-12-08. Checked against the target source text, the group's 2008 papers (Interspeech 2008-527 and 2008-528), Hueber 2012, Tóth 2018, Yu 2025, Dean 2007, Miyajima 2000, Jou 2006/2007, Wand 2007, Uraga 2006, Wrench 2000, the three reused topic tables in the published repository, and the published same-group reviews (Speech Communication 2010; Eigentongue ICASSP 2007; Schultz and Wand 2010).

Severity counts: critical 1, major 5, minor 10.

---

## 1. Critical: the "7 of 14 context-dependent" count includes studies that state they are context-independent

- **Location:** Verdict sentence 1; M06 context-dependent triphones, **Usual approach**; 13-components table M06 cell; Appendix M06 unit topic ("context-dependent units 7 (2 confirmed, both EMG), context-independent 5"); `slots.json` M06 `field`; `extra.json` topics M06 unit `usual_approach` (its `pids` list gives isca-jou06_interspeech as an example of the design); audit keys `filtered_population_<slug>`, `usual_approach_at_target_time_<slug>` and `verdict_<slug>`; `verdict.json` position.
- **Evidence:** Of the 7 pids counted as context-dependent, three say the opposite in their own text. Jou 2006 (isca-jou06_interspeech): "we only trained context-independent acoustic models. Context dependency is beyond the scope of this paper." Jou 2007 (doi-10.1109-icassp.2007.366934) has the same sentence. Wand 2007 (isca-wand07_interspeech): "we restricted the algorithm to a context-independent acoustic model." The published table this review reuses already records the first two as context-independent in its `dated_counts.confirmed_by_reading` ("isca-jou06_interspeech: context-independent phone models"; "doi-10.1109-icassp.2007.366934: context-independent phone HMM plus 29 AF classifier streams"). The remaining four are Walliczek 2006 and Wand and Schultz 2009 (both EMG, confirmed), and Wrench 2000 and Uraga 2006 (MOCHA triphones; whether their input passes the acoustic-input exclusion has not been checked). The correct figure is at most 4 of 14 (pattern match), with 2 confirmed, so context-independent units (at least 8 of 14) were the usual design at the target's time. That also matches the published Speech Communication 2010 review by the same group, which calls a "context-independent HMM-GMM" the usual approach ("10 of the 12 prior"). As written, the two reviews contradict each other.
- **Fix:** Re-tally the unit design from the confirmed readings: context-dependent ≤4 of 14 (2 confirmed, both EMG [4], [5]), context-independent ≥8. Rewrite the Verdict and the Usual approach line to say that the target departs from the usual context-independent design. The design itself has EMG priors [4], [5], and there is one speaker and no repetition, so the verdict stays `standard`, but the reason becomes "prior in EMG, no repetition" instead of "matches the field". Update the table cell, the slots, extra.json, `verdict.json` and the appended audit keys to match. The rewrite is about the same length as the current text.

## 2. Major: the multi-stream gain is credited to an insertion-deletion trade that actually loses accuracy

- **Location:** Verdict sentence 4 ("In open decoding the multi-stream gain trades 910 fewer insertions for 1,488 more deletions"); Where the claims outrun the evidence, bullet 3 ("the open-decoding multi-stream gain is an insertion-deletion trade").
- **Evidence:** Table 1, unconstrained columns A to C: I 1568→658 (−910), D 6043→7531 (+1,488), S 7077→5897 (−1,180). Insertions and deletions together add 578 errors. The whole net gain of 602 errors (1.7% of N = 34,693, matching 59.5 − 57.7) comes from substitutions. The authors say so themselves in §4: "with fewer substitution and insertion errors but more deletion errors". The same pattern holds for the CD systems (B to D: I −1,054, D +842, S −801). The arithmetic 910/1,488 is correct, but the attribution is wrong, and the authors' own statement is not credited.
- **Fix:** For example: "In open decoding the multi-stream gain comes from 1,180 fewer substitutions, while 910 fewer insertions cost 1,488 more deletions, as §4 notes (Table 1; inference)". Keep the insertion-penalty question, because fewer insertions with more deletions is what a stricter penalty produces. In the bullet, change "is an insertion-deletion trade" to "shifts insertions to deletions".

## 3. Major: the banned term "term search" is used as the count tier throughout, and the Verdict counts carry no tier

- **Location:** `.md`: M06 Usual approach ×2 ("term search, Appendix"), the table M06 cell, Appendix ×3 ("term-search matches"). `slots.json` M06 `field`. `extra.json` and `<slug>.json` topics `usual_approach.design` and `.tier` ("term search, unique studies", "term search, mention count"). Audit keys `usual_approach_at_target_time_<slug>` for both M06 tables. `verification_status.open_items[0]` ("from the DOI record").
- **Evidence:** "term search" and "DOI record" are on the banned list. The fixed tier term in the glossary and in the reused tables is "pattern match" (the reused tallies say `"tier": "pattern match"`). The Verdict states "7 of 14" and "21 of 53" with only "(Appendix)", so these counts have no tier.
- **Fix:** Replace every "term search" or "term-search" with "pattern match" (in the Appendix, "118 pattern match (unique studies)"). In the Verdict, add "(pattern match)" to both counts. Reword the open item to "Wand and Schultz (BIOSIGNALS 2009, Porto, January 2009); either date is prior to the target". The JSON key `term_search_unique` would also be better named to match the reused tables (`string_match_unique`), although only values are banned.

## 4. Major: the Verdict says "neither the fusion gain ... is tested", but the gain over feature fusion is tested

- **Location:** Verdict sentence 4.
- **Evidence:** Table 1 compares the multi-stream system with feature fusion under both CI (A against C) and CD (B against D) units. What is missing is a comparison with the best single stream (no tongue-only or lip-only decoder), so neither the gain of fusion over one stream nor the "tongue carries the most important part" claim (§4) is tested.
- **Fix:** "...with no tongue-only or lip-only result, neither the gain over the better single stream nor the claim that the tongue carries most of the information (§4) is tested." This adds about 25 characters. Section 14 gives room for it.

## 5. Major: Δ is called "no method or test", although Table 1 defines it as a 95% confidence interval; the one gain it fails to clear is not named

- **Location:** Where the claims outrun the evidence, bullet 1; Questions bullet 3; `slots.json` M12 note ("no significance test").
- **Evidence:** The Table 1 caption says "Δ is the 95% confidence interval". The 2008 paper gives Δ 0.9% at N 33,637. Taken at face value, the CD gains (4.9 and 3.2 points) clear non-overlapping intervals. The unconstrained multi-stream gain does not: 57.7 + 1.0 = 58.7 and 59.5 − 1.0 = 58.5. That is the claim the interval fails to support, and the review does not say so. Its complaint is also partly wrong, because an interval is reported. The method is missing, and the value is identical to one decimal in all eight cells.
- **Fix:** "Δ, given as a 95% confidence interval (Table 1), is 1.0% in all eight cells with no stated method; on it the unconstrained multi-stream gain (1.8 points) is inside overlapping intervals (inference)." This is about the same length as the current bullet. Change the M12 note to "Δ method not stated".

## 6. Major: the M06 state-of-the-art line makes a numerical comparison across protocols and leaves out the condition that decides it

- **Location:** M06 context-dependent triphones, **State of the art** ("The target's 34.4% phone error is 6 points higher, under other conditions (inference)"); table M06 SOTA cell.
- **Evidence:** Tóth 2018: Table 1 test PER 28.4% (adapted multi-task, full image). It uses a phone bigram LM tuned on the development set (§3.4), a Hungarian female speaker, 82 fps, and "tri-state monophone models" (§3.1). The target uses no LM, 29.97 Hz and English. The rules forbid treating cross-protocol numbers as like-for-like, so stating the gap ("6 points") breaks that rule even with "other conditions" attached. The line also omits the condition that matters most for this slot: today's best ultrasound phone result comes from context-independent units. The Hueber 2012 line says "context-dependent HMMs". In fact Hueber 2012 uses the same tree-tied, two-visual-stream recipe (§3.3) on a different female speaker, 10 sessions, 1,110 sentences and 60 fps, with a 3k-word constrained score of 78.3%. Its 68.4% therefore reflects acquisition and data under an unchanged model.
- **Fix:** Drop the "6 points higher" sentence. Add "monophone targets" to the Tóth conditions. Write "the same context-dependent multi-stream recipe" for Hueber 2012. The net change in length is about zero or negative.

## 7. Minor: "Tree clustering appeared for EMG at the same conference [8] [concurrent]" contradicts the review's own prior [4]

- **Location:** M06 context-dependent triphones, paragraph 3.
- **Evidence:** In the review, [4] (Wand and Schultz, BIOSIGNALS, January 2009, prior) already has "600 tree-clustered EMG models". What Wand 2009 [8] adds is decision-tree bundling of phonetic features.
- **Fix:** "Tree-bundled phonetic features appeared for EMG at the same conference [8] [concurrent]."

## 8. Minor: the capacity confound leaves out that both Gaussian counts were tuned

- **Location:** M06 context-dependent triphones, paragraph 3 ("about 7,200 Gaussians against 3,840 ... part of the gain can be capacity").
- **Evidence:** 1,800 × 4 = 7,200 and 40 × 3 × 32 = 3,840 are correct (inference). But §2.3 says that for the baseline "the optimal number of Gaussian per state was found to be 32" on the validation lists, and §3 says 4 was "found to be" optimal for the tied models. The CI baseline was therefore at its tuned capacity, which weakens the confound as stated.
- **Fix:** "...against 3,840 in the baseline, each tuned on validation (§2.3, §3; inference), so the gain is not a mixture-count artefact, but tied states are not compared at equal Gaussians." Alternatively, cut the sentence and keep the "What the field needs next" item.

## 9. Minor: the target's own baseline reference (its [6], Interspeech 2008-527) is not named

- **Location:** Verdict sentence 3; M06 Usual approach lines; References.
- **Evidence:** The target says the baseline is "similar to that used in [6]" (§1). Its [6] is "Towards a Segmental Vocoder ...", Interspeech 2008, pp. 2028–2031 (doi 10.21437/Interspeech.2008-527), which reports the same 60 ± 0.9% (its Table 1). The review's [2] (2008-528) is not in the target's reference list. Merging the two as one experiment is correct, but the review should say that the target itself cites the 60% system and never reports the drop to 57.7. Also, 2008-528 §4 already announced the plan to "compare the feature fusion strategy to a multistream HMM-based approach", which supports the "transfer" reading.
- **Fix:** Add [2008-527] beside [2] in Verdict sentence 3 ("the 60% of the system the paper itself cites (§1)"). Optionally note the 2008 announcement in the fusion Usual approach.

## 10. Minor: the AVSR usual approach is overstated in the Verdict, and the "lower bound" can be resolved

- **Location:** Verdict sentence 1 ("the AVSR design named by 21 of 53"); Appendix AVSR topic ("Before 2008-08, a lower bound for the 2009-03 cutoff").
- **Evidence:** The reused table (dated counts from the Papandreou 2009 review) gives prior 53 with feature concatenation 23 and multi-stream/stream weights 21, both mention counts. Concatenation is named more often, so multi-stream is not "the" AVSR design. The cutoff gap is small and known. The same table's [concurrent] bin (2008-08 to 2009-08) holds 6 studies, 3 of which name multi-stream, plus 1 date-unresolved study, so the true prior figure at 2009-03 is 21–24 of 53–59. Calling 53 a lower bound is accurate and acceptable, but the range is cheap to state.
- **Fix:** In the Verdict: "an AVSR design named by 21 of 53 prior AVSR studies (pattern match; concatenation 23)". In the Appendix: "21–24 of 53–59 at 2009-03, from the 2008-08 count plus that table's 6 [concurrent] studies".

## 11. Minor: Dean 2007's audio-visual finding is stated as fact for tongue and lip weights

- **Location:** M06 tongue and lip stream fusion, paragraph 2 ("Tuned weights mainly normalise the two streams' score ranges rather than measure their contribution [12], so 0.7 does not show ...").
- **Evidence:** Dean 2007 (Abstract) shows this for audio and video streams on XM2VTS. Here the two streams are both 30 PCA coefficients with Δ and ΔΔ (§2.2), so they have equal dimension, and applying Dean's result to them is an inference. The Yu 2025 comparison (lips 26.33 against tongue 30.93, Table 5) uses a different front end, sensor and speaker, so it is weak counter-evidence.
- **Fix:** Add "(inference)" after [12], and "with another front end" after the Yu clause.

## 12. Minor: the M05 table row says "As in [2]" although the coefficients differ

- **Location:** 13-components table M05; `slots.json` M05 `field`.
- **Evidence:** 2008-528 §2.3: "(n,m,p) ... (20,15,15)", with frontal lips 15, against 30+30 in the target (§2.2). The review's own Verdict says "other coefficient counts".
- **Fix:** `field`: "Ultrasound plus frontal lips, 20+15 PCA [2]".

## 13. Minor: the Wand and Schultz year is inconsistent, and process wording appears in the published values

- **Location:** `extra.json` and `<slug>.json` topics M06 unit `verdict` ("Wand and Schultz 2008 read"); audit `verdict_<slug>`.
- **Evidence:** The references, the bib and the published Schultz and Wand review all give BIOSIGNALS 2009. "read" is process wording in a value that will be published in the components table.
- **Fix:** "...(EMG; Wand and Schultz 2009)".

## 14. Minor: audited slots have `matched` null while the table shows counts

- **Location:** `slots.json` M06 and M12 (`matched: null`, `matched_tier: "slot-filled (no count shown)"`) beside the `field` values "7/14" and "2/2 prior".
- **Evidence:** The writer brief says `matched` is an int for audited slots with a design count, and null only for unaudited slots. M12 has a confirmed design count (2 of 2). M06 has a pattern-match count that needs correcting under section 1.
- **Fix:** M12 `matched: 2`, `n: 2`, `matched_tier: "confirmed"`. M06 gets the corrected count with `"pattern match"`.

## 15. Minor: Question 4 asks something §2.3 already answers

- **Location:** Questions for the authors, bullet 4 ("Does the dictionary hold each test list's words?").
- **Evidence:** §2.3: "the phonetic decoder is forced to recognize words contained in the CMU Arctic sentences", and the test lists are those sentences. The review's own bullet 4 under Where the claims outrun the evidence already draws that conclusion.
- **Fix:** Delete the question. This frees about 50 characters for sections 4 and 9.

## 16. Minor: a process note in the Appendix

- **Location:** Appendix, M06 unit topic: "the target's four records merged".
- **Evidence:** This describes our own duplicate records, not the literature. The published Speech Communication review has the same kind of phrase, but it is still a process note.
- **Fix:** Delete it (the Appendix does not count toward the 7,000-character limit).

---

## Checked and found correct (no change needed)

- Table 1 values and differences: 57.7/67.4, 62.6/70.6, 59.5/71.1, 65.6/74.7; CD +4.9/+3.2; MS +1.8 ("2%") / +3.7; N 34,693 in every cell.
- Baseline against the 2008 result: 2008-528 Table 1 frontal 60% ± 0.9, N 33,637, 34-list jackknife with no held-out lists, 20+15 coefficients. The 2.3-point and 5.6-point differences, and the point that N rises although two lists leave the test, are correct. The alignment models also differ: TIMIT-trained and refined in 2008 §2.2, trained on the recorded database in 2009 §2.3. That is a likely source of the N change and could be cited instead of a bare "(inference)".
- Gaussians: 1,800 clusters × 4 and 40 × 3 × 32 match §3 and §2.3. The tree questions use gestures with no comparison to a standard set (§3), and glottal and velum questions are excluded.
- Closed vocabulary: §2.3 supports it. The Conclusions call the unconstrained task "open-vocabulary" and the 2.5k task "vocabulary ... limited".
- Yu 2025 Table 5, TaL1: 23.34 / 26.33 / 30.93, 4-gram LM (§2), 11% relative (inference) correct. Ribeiro 2021: 29.59 modal and 38.42 silent, in-domain bigram, trained on modal speech, matching the published M12 table. Tóth 2018 28.4% test is correct as a value. Hueber 2012 68.4% unconstrained is correct. Dean 2007's quote is in the Abstract. Miyajima 2000 model-dependent stream weights and Jou 2007 weighted parallel streams are confirmed.
- DOIs checked against the source text or records: 2009-226, 2008-528, 2007-283, 2006-425, 2009-228, ICSLP.2000-446, 2018-1078, 2012-225, 2021-23, 10.5220/0001549601550162, 10.1109/ICASSP.2007.366934, 10.1186/s13636-025-00403-8, 10.1016/j.specom.2009.11.004.
- Chronology: window 2009-03 to 2010-03. Wand 2009 and Speech Communication 2010 are [concurrent]. Tóth 2018, Hueber 2012, Ribeiro 2021 and Yu 2025 are [later]. BIOSIGNALS 2009 (January) is prior. The labels agree with the published Speech Communication 2010 review, which labels this target [concurrent], and with the Schultz and Wand review, which treats BIOSIGNALS 2009 as prior. The Speech Communication review's figures for this target (57.7, 62.6, 65.6, 8 points, 1,020 sentences) agree with this review. Its usual-approach statement for M06 (context-independent) conflicts with this review's (section 1).
- Append-only: in all three reused tables (M06 articulatory-recognizer-unit-and-context-modeling, M06 avsr-stream-fusion-and-weighting, M12 ultrasound-recognition-test-condition), every published key, including `tally`, `usual_approach`, `state_of_the_art`, `candidates` and `used_by`, is unchanged. The published `read_fulltext` lists are exact prefixes of the local ones, which add 5, 4 and 1 entries. All other additions are slug-suffixed keys. The M12 additions are one `read_fulltext` entry plus four slug-suffixed keys, so they do not collide with the concurrent silent-vs-vocalized append.
- No Japanese and no model names were found. The only banned-term hits are those listed in sections 3, 13 and 16.

# Evaluator: a language model separate from the writer

Review: deep-learning-the-eeg-manifold-for-phonological-categorization-from-active-thoughts (Saha, Fels, Abdul-Mageed, ICASSP 2019, arXiv 1904.04358v1, first public 2019-04). Date: 2026-12-08.

Checks that passed:
- Version: the wiki source is arXiv 1904.04358v1, the target itself. The SHA-256 753e49c4… matches the PDF and extra.json.
- Bibliography: the author order, DOI and pages 2762-2766 match the first page and the DOI metadata. The DOI metadata also matches refs 2–9: the AAAI 33(01) 10019-10020, TASLP 25(12) 2292-2300, SMM 2020 21-25, ICASSP 2015 992-996, JNE 15(1) 016002, Front. Hum. Neurosci. 18:1398065, JNE 7(4) 046006 and Front. Neurosci. 10:175.
- Window: the window (prior before 2018-10, [concurrent] 2018-10 to 2019-10) is correct.
- AAAI-19 dating and status: the abstract is correctly dated 2019-01 (conference presentation; arXiv posting and the OJS issue came later). It is correctly a same-group prior. The target cites it as "our recent work [17]" (§1) and "to appear in AAAI, 2019" (ref. 17). The [concurrent] auto-label on ref 2 agrees with the M06 sentence "[concurrent] by date but cited by the target as its own prior work" and with the Appendix. The wording has no process notes.
- Arithmetic: all of these check out.
  - Table 3 mean: 77.904.
  - Sharon and Murthy BP(EA) mean: 80.882, a gap of 2.98.
  - Kappa against 50%: (87.96−50)/50 = 75.92 and (74.57−50)/50 = 49.14. Both match §3.3.
  - Gains over [18]: 18.91, 9.95, 67.15, 2.83 and 13.70. Their mean is 22.51, or 11.35 without C/V.
  - Majority rates: 7/11 = 63.6% and 9/11 = 81.8%. The mean majority rate is 70.9, so the target's mean is 7.0 points above it.
  - Held-out margins: 3.4 and 0.2 points.
  - Signal count: 14×11×11 = 1694.
  - Sample SD of Table 3: 5.41.
- Quotes: each quote checked appears verbatim in its source. This includes §3.2 "randomly shuffled", §2.2 "essentially different" and "per-channel 1-D covariance", AAAI-19 "three supervised and single unsupervised learning step" and its 64x64 label, Rezazadeh Sereshkeh's 57.8% binomial bound (combined sessions), and Carvalho et al.'s "most of which are unbalanced" and Bonferroni alpha 0.0125.
- Denominators within the review: they are consistent. M06 has 19 + 3 + 1 + 4 = 27, and M12 has 10 classified + 17 unclassified = 27. These numbers agree across the text, slots.json and extra.json.
- M12 behind rule: four earlier decoders were read, and each references chance on its own headline accuracy: Deng 2010, Yoshimura 2016, Nguyen 2017/18 and Rezazadeh Sereshkeh 2017. The best of them is named.
- Wording: there is no Japanese, no tool or model name, and no banned wording in the review text or the JSON values. The only hits are the allowed tier machine values ("pattern-based term search", "pattern_match_unique") and review_basis "full_text".
- Gate: check_review.py gives 0 FAIL and 1 WARN (read count from reused tables). The body is 6,990 characters.

Findings: 0 high, 6 medium, 8 low.

---

## 1. Medium: "Under the same protocol" overstates how comparable Sharon and Murthy is
- **Location:** Verdict, last sentence ("Under the same protocol Sharon and Murthy [later] reach a mean of 80.88%").
- **Evidence:** The leave-one-subject-out protocol, the 14 subjects and the five tasks match the target, but two conditions differ:
  - The model is trained with spoken-phase EEG as a support view (Sec. 5.1: "HL-projected CorrNet features of the analysis+spoken phase EEG … performs best").
  - It uses a fixed subset of 10 channels taken from earlier work (Sec. 4.2).
  - Its grid search (Sec. 4) also does not say which data were used for selection.

  The M06 State-of-the-art line names the spoken-phase training condition correctly, but the Verdict contradicts it.
- **Fix:** Replace "Under the same protocol" with "Under leave-one-subject-out with spoken-phase EEG added in training". This adds about 20 characters; take them from finding 9 or from the M06 closing sentence (see the budget note).

## 2. Medium: the M06 State of the art lacks the chance and majority condition that M12 calls decisive
- **Location:**
  - M06 "**State of the art:**" line.
  - The 13-components M06 cell.
  - extra.json state_of_the_art.metric, which says "no chance level stated" but is not reflected in the text.
- **Evidence:** M12 argues that accuracy on these unbalanced tasks has to be read against majority rates, and that a later work (Carvalho et al. 2024) finds subject-independent decoding not significantly above chance. Yet the M06 state of the art is given as a bare accuracy, 80.88%, with no reference. By the review's own inference, that mean is about 10 points above the mean majority rate of 70.9%, and C/V 89.39% is about 7.6 points above 81.8%. As written, the two later works look contradictory (80.88% under LOSO against "not above chance" under LOSO), and the text never reconciles them. The rules require state-of-the-art lines to state chance.
- **Fix:** In the M06 SOTA line, after "(Table 1) [[4]]", add "also with no chance or majority reference". Optionally add "(about 10 points above the mean majority rate, inference)". This adds about 45–90 characters; cut the same amount elsewhere.

## 3. Medium: the M06 usual-approach count is labelled "term search", but 17 of the 27 studies were not counted that way
- **Location:**
  - M06 "**Usual approach:**" ("19 of 27 … (23 classified, 4 unclassified; term search, Appendix)").
  - Appendix M06 bullet ("19 of 27 (term search; …)").
  - slots.json M06 field "(term search)".
- **Evidence:**
  - Only 10 of the 27 priors have source text. The other 17 are classified as the target's §1 and the published study lists describe them (extra.json at_target_time.tier). Eleven of the 19 "shallow" studies come from that group.
  - D'Zmura 2009 and González-Castañeda 2017 are each put in the shallow class from one §1 sentence that is only a group statement: "Such works mostly involve traditional signal processing or manual feature handcrafting along with linear classifiers (e.g., SVMs)".
  - This §1 sentence is also the authors' own description of the usual approach, and the review does not credit them for it. The rules ask that claims the authors make themselves be credited.
- **Fix:** In the M06 Usual-approach line, replace "term search" with "10 from source text, 17 as the target's §1 and published study lists give them". Add "as the authors themselves note (§1)". Keep the slots.json field consistent with this, for example "19 of 27 prior (source text and published lists)".

## 4. Medium: the covariance-input count and the population size do not reconcile with the just-published CVC review
- **Location:** Appendix, M06 bullet ("Covariance-type input 3 of 27 (Nguyen 2017, Qureshi 2018, AAAI-19 …)") and the shared-setting paragraph (27 prior).
- **Evidence:**
  - The published CVC vowel review uses the same topic table with a later cut (prior before 2019-04). It counts "covariance or cross-correlation connectivity as input: 2 ([Qureshi], [Saha and Fels])" and makes Nguyen et al. a "boundary case: covariance descriptors". This review, at an earlier cut, counts 3 by adding Nguyen as an input case, and moves the boundary case to Mohanchandra 2016. A population with an earlier cut cannot contain more covariance-input priors than one with a later cut unless the boundary changed, and the Appendix does not say that it did.
  - Likewise, the CVC review has 22 priors before 2019-04, while this review has 27 before 2018-10. The difference is 7 priors this review adds from the target's reference list and the published 2019-06 list: D'Zmura 2009, Zhao and Rudzicz 2015, Sun and Qin 2016, González-Castañeda 2017, Ghane 2015, Balaji 2017 and Cooney 2018. extra.json records this, but the Appendix does not.

  Counting Nguyen as input is defensible: tangent-space covariance descriptors feed the relevance vector machine (Abstract quote in notes p6), and the published Interspeech review also says the covariance input "follows Nguyen et al.". The text simply has to state it.
- **Fix:** Add one clause to the Appendix M06 bullet: "Nguyen counts as input (covariance descriptors feed the classifier), where the CVC entry treats it as a boundary case". Add one clause to the shared-setting paragraph: "seven priors from the target's references and the 2019-06 list are added to the published 2019-04 list". This adds about 170 characters to the Appendix, which is outside the body limit.

## 5. Medium: the M12 behind condition is not stated exactly; the majority-baseline argument is not part of the rule, and the target does report kappa
- **Location:**
  - Verdict, sentence 3 ("M12 is behind the best comparable work [3]: the leave-one-subject-out results carry no chance or majority reference, although a constant majority answer scores …").
  - M12 closing sentence ("The rule is met by four earlier read decoders that test chance …").
- **Evidence:**
  - The plan's M12 inclusion rule counts kappa as a chance reference: "stated level, binomial bound, test or kappa". The target reports kappa (Fig. 4: "Kappa coefficient values for above-chance accuracy based on Table 2"), so it meets the counted design on its pooled split.
  - The condition that the four read priors meet and the target does not is narrower: a chance reference on the headline accuracy. Here that is Table 3, the held-out-subject results.
  - The majority-rate point is the reviewer's own argument and is not part of the rule. The Appendix itself says "Class-balance terms in 4 of 10, none setting a majority baseline". Putting "no chance or majority reference" directly after "behind" reads as though the priors set majority baselines.
- **Fix:**
  - In the Verdict, write "the leave-one-subject-out results (Table 3) carry no chance reference, and Fig. 4's kappa uses 50% on the pooled split. A constant majority answer …".
  - In the M12 closing sentence, write "… four earlier read decoders that reference chance on their headline accuracy, which Table 3 lacks".
  - Keep the length about the same by dropping "or majority".

## 6. Medium: the majority-rate inference does not state its prompt-to-category mapping, and the "equal trials" assumption conflicts with the review's own 1913 ≠ 1694 point
- **Location:** M12 paragraph ("With the 11 prompts of §3.1 and equal trials, majority rates are 63.6% … and 81.8% …") and the Verdict ("about 64% on three tasks and 82% on C/V and /uw/ (inference)").
- **Evidence:**
  - The paper never lists which prompts form each positive class. §3.1 names only the tasks and defers to [18, 19]. The rates follow from a phonemic mapping of the 11 prompts:
    - bilabial: /piy/, /m/, pat, pot
    - nasal: /m/, /n/, knew, gnaw
    - /iy/: /iy/, /piy/, /tiy/, /diy/
    - C/V vowel-only: /iy/, /uw/
    - /uw/: /uw/, knew

    That mapping is the reviewer's assumption. It is recorded only in verification_status and in the Questions for the authors.
  - "Equal trials" cannot hold exactly. The 1913 signals of §3.2 are not divisible by 11. Sharon and Murthy (Sec. 4.1) give 12 presentations per prompt where the target says 11. The review's own last bullet in "Where the claims outrun the evidence" makes this point.
- **Fix:** Write "Taking each prompt's category from its phonemes (4, 4, 2, 2 and 4 positive prompts of 11) and near-equal trials, majority rates are about 63.6% … and 81.8% … (inference)". This adds about 45 characters; cut the same amount elsewhere (see the budget note).

## 7. Low: the M12 usual-approach count is a term-mention count but is worded as a design
- **Location:** the M12 "**Usual approach:**" line ("8 of 10 prior decoders with source text state or test chance (term search, mention count …)") and slots.json M12 matched_tier.
- **Evidence:**
  - The tally counts studies whose text contains "chance", "kappa", "permutation" or "binomial" (extra.json chance_term.tier "term search, mention count"). Only 4 of the 8 were read and confirmed to test chance on their own accuracy (Deng, Yoshimura, Nguyen, Rezazadeh Sereshkeh). Suppes 1997, Torres-García 2012, Mohanchandra 2016 and Min 2016 are term hits only.
  - The published Interspeech and CVC reviews word the same tally as "carry a chance term". The CVC slots.json matched_tier also includes "mention count", which this review's M12 matched_tier omits.
- **Fix:**
  - Change "state or test chance" to "carry a chance term (4 read and confirmed)". This is about the same length.
  - Set the M12 matched_tier to "regex term search (unique studies, mention count, prior to target; count in field)".

## 8. Low: the Verdict states the selection leak as a fact; the body labels it as inference
- **Location:** Verdict sentence 4 ("settings were chosen on a pooled split containing every test subject (§3.2)"). Compare the first bullet of "Where the claims outrun the evidence" ("… so each test subject took part in selection (inference)").
- **Evidence:** §3.2 says that signals "from 14 individuals" were randomly shuffled into train, development and test sets. That every held-out subject is in the roughly 10% development set is very likely, but it is an inference.
- **Fix:** Write "settings were chosen on a pooled split drawn from all 14 subjects (§3.2)". This saves about 5 characters.

## 9. Low: the second bullet of "Where the claims outrun the evidence" does not say what the overreach is
- **Location:** the bullet beginning "'Subject-independent' is offered as the contribution (Abstract, §4), yet §3.2 runs leave-one-subject-out 'to perform a fair comparison …'".
- **Evidence:**
  - Sec. 4 says previous approaches "mostly deal with subject-dependent classification" (notes t104), while §3.2 says leave-one-subject-out matches "previous methods reported on the same dataset". Table 3 does not say which protocol produced the comparator values (notes t68: "exact baseline protocol is not restated").
  - Carvalho et al. say Zhao and Rudzicz reached "between 80 and 91%" on /uw/ and C/V. Table 3 gives 79.16 and 18.08. This is evidence that the comparator values come from a different protocol, or are misreported.

  As written, the reader has to work out the conclusion alone.
- **Fix:** Rewrite the bullet: "Sec. 4 calls earlier KARA ONE work mostly subject-dependent, yet §3.2 presents leave-one-subject-out as matching it; Table 3 does not state the comparators' protocol, and Carvalho et al. report 80 to 91% for [18] on /uw/ and C/V [[7]]." Then drop the duplicate clause "Carvalho et al. report 80 to 91% for that paper on /uw/ and C/V [[7]]" and "Sharon and Murthy list it with 8 subjects against 14 [[4]]" from the M12 paragraph. Overall this saves characters.

## 10. Low: the 13-components M06 state-of-the-art cell drops conditions and the inference label
- **Location:** the 13-components table, M06 State of the art ("5 binary tasks, LOSO, 14 subjects: mean 80.88% [[4]] [later]"), from slots.json M06.sota.
- **Evidence:** The mean is the reviewer's calculation; Sharon and Murthy report only per-task values. The cell also omits the spoken-phase EEG used in training, the condition that separates their setting from the target's (finding 1).
- **Fix:** Change slots.json M06.sota to "5 binary tasks, LOSO, 14 subjects, spoken-phase EEG in training: mean 80.88% (inference) [@sharon2020correlation] [later]".

## 11. Low: Sharon and Murthy attribute the target's Table 3 row to the group's Interspeech paper; notes entry s6 mislabels it
- **Location:** notes.json s6 ("Sharon and Murthy Table 1 lists the target [36] with 14 subjects"), which supports "Sharon and Murthy list it with 8 subjects against 14" in the M12 paragraph.
- **Evidence:**
  - In Sharon and Murthy, ref. [36] is "P. Saha, M. Abdul-Mageed, and S. Fels, 'Speak your mind! …,' arXiv:1904.05746". That is the [concurrent] Interspeech 2019 paper, not the ICASSP target.
  - The published Interspeech review states that its Table 4 held-out values "equal the ICASSP network's" (Table 3 here). The same leave-one-subject-out numbers are therefore reported twice by the group.
- **Fix:** Correct the s6 text to "lists the group's Interspeech 2019 paper [36], whose 14-subject row equals the target's Table 3". If the 8-versus-14 clause stays in the body (see finding 9), write "against 14 for this row".

## 12. Low: the M12 known-item recall of 0.0 is reported without context
- **Location:** Appendix, M12 bullet ("Known-item recall of the table: 0.0.").
- **Evidence:** The M12 audit records seeds_in_wiki 1 and found 0. The missed seeds include Min 2016, Suppes 1997 and Yoshimura 2016, which are all in this review's population of 10 with source text. The figure therefore describes the shared table's earlier term query, not this review's population, which was built from the published list. The published CVC review words the same figure as "computed for an earlier target".
- **Fix:** Write "Known-item recall of the table, computed for an earlier target: 0.0". This is in the Appendix, so the body length is unaffected.

## 13. Low: Nguyen et al. are dated two ways
- **Location:**
  - Appendix: "Nguyen 2017" (twice).
  - extra.json: "Nguyen 2017".
  - Reference 6: "Journal of Neural Engineering, 2018, 15(1)".
- **Evidence:** The DOI metadata gives issue 15(1) and an online date of 2017-12-01. Years should agree across the text, table and References.
- **Fix:** Write "Nguyen 2018 (online 2017-12)" once in the Appendix, and "Nguyen 2018" elsewhere.

## 14. Low (record only): published reviews of the same group treat the AAAI-19 abstract differently
- **Location:** Appendix shared-setting paragraph; reference 2.
- **Evidence:** This review is correct to count the AAAI-19 abstract as a same-group prior (target §1 and ref. 17). However, the published Interspeech 2019 review uses the same 2018-10 cut and lists the AAAI-19 abstract as [concurrent], not as a prior. Its population is also different (14 electrophysiological priors, 13 of 14 with a chance term, against 27 and 8 of 10 here).
- **Fix:** No change to this review's text. Record the discrepancy in verification_status.open_items so the owner can align the Interspeech review later.

---

**Body budget (6,990 of 7,000).** Cuts available to offset findings 1, 2, 5 and 6:
- The M06 closing sentence "Verdict: standard; the hierarchy is the group's earlier design and the increments are shown on one pooled split." can become "Verdict: standard." The reasons are already given. This saves about 95 characters.
- The two M12 clauses moved or dropped under finding 9 save about 120 characters.
- Finding 8 saves about 5 characters.

Together these cover the additions from findings 1, 2, 5 and 6, which come to roughly 110–200 characters.

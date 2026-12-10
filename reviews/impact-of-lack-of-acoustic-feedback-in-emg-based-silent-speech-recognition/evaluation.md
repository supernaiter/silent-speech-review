# Evaluator: a language model separate from the writer

Date: 2026-12-10. Review: impact-of-lack-of-acoustic-feedback-in-emg-based-silent-speech-recognition (Janke, Wand, Schultz, Interspeech 2010, doi 10.21437/Interspeech.2010-712).
Sources checked against: target text (papers/isca-janke10-emgfeedback/source/text.txt), B-INTERFACE 2010 (doi-10.5220-0002814100220031/source/sc_text.txt), Wand 2011 (isca-wand11_interspeech), EMG-UKA 2014 (isca-wand14b_interspeech), Herff 2011 (isca-herff11_interspeech), Wand 2009 (isca-wand09_interspeech), Deng 2009, the M03 audit, slots/verdict/extra/notes/plan JSON, claims.md. DOIs resolved against the DOI registry.
Gate state when evaluated: check_review 0 FAIL / 0 WARN (body 6,825 characters); verify_quotes 76 found, 0 missing, 9 unchecked.

Counts: 3 high, 5 medium, 6 low (14 findings).

---

## 1. HIGH: the standing anchor is not the best prior value in the predecessor

- Location: Verdict sentence 1; `verdict.json` `short`, `standing.prior_best`; `<slug>.json` `expert_take_long`.
- Evidence: B-INTERFACE 2010, Sec. 5 results table: "whispered/silent 55.88% 51.07% 50.31% 52.77%". The Cross-Modal Labeling baseline with a whispered base and no mapping is 50.31%, which is lower than the 50.70% audible-base mapped value the review uses. The review cites 50.31% itself in M03 ("whispered-base mapping worsening the silent-trained recognizer from 50.31% to 52.77%"). Because Table 1 of the target does not name its base mode (Sec. 5, the review's own question), the best earlier comparable value is the lower of the two base modes. Other differing conditions: the predecessor reports 16 sessions (corpus table "TOTAL 16") and states "Our electrode setting uses five channels" (Sec. 2); the target says it uses six channels (Sec. 2). Neither paper says whether its mean is weighted per speaker or per session ([2] says only "The average WER"; the target says "averaged over all speakers", Sec. 5).
- Fix: Anchor the standing to 50.31% ([2], whispered base, cross-modal labeling, no mapping; 50.7% with audible base and mapping). In sentence 1, say that the session set (16 vs 22), the channel count (5 vs 6) and the averaging basis (not stated in either paper) differ. Update `short`, `standing.prior_best`, `standing.basis` and `expert_take_long` to match. Other priors checked: Wand 2009 (EMG-PIT) reports most speakers above 80% WER, with one speaker at 30.10% after several earlier silent sessions (Sec. 4.1). That is one speaker on a different corpus, not a comparable mean. Jou 2006 and Schultz & Wand 2010 report audible EMG only (audit decisions), so neither anchors the silent result. No better comparable silent mean before 2010-09 was found.

## 2. HIGH: the standing is not coherent across Verdict, M03 section and `standing.basis`

- Location: Verdict sentence 1; M03 section, paragraph "Averaging decides the ranking…"; `verdict.json` `standing.basis`; `slots.json` M12 note; `extra.json` `verification_status.open_items[0]`.
- Evidence: Sentence 1 sets 54.52% against 47.13% and 48.29% without qualification, so the paper reads as behind at publication and today. The M03 section then says "Per speaker, the later 47.13% and 48.29% become 64.27% and 67.63% <!--calc-->, both above 54.52%", which makes the paper ahead of later work on a per-speaker basis. `standing.basis` states as fact that "the target averages per speaker". The M12 note ("averaging basis … not stated") and open_items[0] ("The averaging basis of Table 1 … is not stated in the paper") say the opposite.
  - Arithmetic, verified. Wand 2011 Table 1 silent column per speaker (92.93, 16.79, 89.90, 67.15, 80.80, 63.60, 81.80, 21.20): the unweighted mean is 64.27%, and weighting by the sessions (4, 11, 1, 2, 1, 1, 2, 2; 24 in total) gives the published 47.13%. EMG-UKA 2014 Table 4 silent column (92.23, 32.80, 99.00, 61.10, 80.80, 61.60, 76.25, 37.23): the unweighted mean is 67.63%.
  - Legitimacy: the recomputation is legitimate and is the closer match if the target's mean is per speaker. Equal speaker weights also neutralise most of the session-count difference (22 vs 24 vs 32 multi-mode sessions). The 2014 paper itself separates the two bases: its Table 4 caption says "the total WERs are computed on a per-session basis, not on a per-speaker basis". The review should cite that sentence, because it shows the authors' group treats the two bases as different numbers.
- Fix: State one position and use it everywhere. Sentence 1 should give the per-session and per-speaker values for today, and say that the target's basis is unstated (or argue for per-speaker with the evidence in finding 4, marked `<!--calc-->`). Make `standing.basis` agree with the M12 note: either "unstated; per-speaker reading supported by …" or plain "unstated". If neither basis can be fixed, `at_publication` "no shared measure" is more defensible than "below the best".

## 3. HIGH: the M03 "standard" verdict contradicts design rule (a) that the review itself satisfies

- Location: M03 section, "Verdict: standard…"; Verdict sentence 3; `slots.json` M03.
- Evidence: SKILL step 4, `ahead` (a): "none of the N earlier studies on the topic has the same design (N in the Appendix with its tier) and the deciding priors named in the text were read in full … and do not have it". review-format rule 7 says `ahead` "can be earned by design", and SKILL adds "A lone unrepeated run does not veto `ahead`; it is a separate M12 finding." The review meets (a) on its own evidence: "The design is new against all 5 earlier studies (Appendix)". The audit tally gives `phone_class_conditioned_mapping: 0` of 5 at the confirmed tier, and the closest prior [2] was read; its mapping is session-wide ("The result is averaged over all utterances of one session", Sec. 5 step 2). The review's stated reason ("neither a matched result nor a new capability") tests only (b) and (c) and never addresses (a). The missing session-wide control and the unstated test-time alignment bear on whether the gain is credited to the design. They do not bear on design novelty, so they belong as caveats. (rules.txt asks for repetition across subjects. The data hold 8 speakers and 22 sessions, but only a pooled mean is reported. If the writer relies on that rule, the text must say so; the current text does not.)
- Fix: Change M03 to `ahead` (design), naming [2] as the deciding prior and the 0-of-5 count, and keep the critique as caveats in the same paragraph: no session-wide control on the same 22 sessions, selection of the better class on the test set, test-time frame classes. The alternative is to keep `standard` and state which rule blocks (a), and why the newest rules do not apply. Deng 2009 [8] is named in the usual-approach line but is not among the papers read in full. Its design is A and it does not decide the phone-class novelty, which is acceptable, but the Appendix should list the deciding prior for (a) as [2], with [5] and [6].

## 4. MEDIUM: the 7.31-point baseline rise is attributed to corpus growth without support

- Location: M03 section: "the unmapped baseline rose by 7.31 points when the corpus grew from 16 to 22 sessions <!--calc-->".
- Evidence: Arithmetic correct (61.67 − 54.36 = 7.31; 61.67 − 54.52 = 7.15). The cause is not established, and the session composition points the other way. The predecessor lists speaker 2 with 6 sessions (corpus table). The target says speakers recorded "between one and eleven sessions" (Sec. 2), and in Wand 2011 speaker 2 has 11 sessions with 16.79% silent WER. Adding about five sessions of the best speaker would lower a session-weighted mean, not raise it. A change to per-speaker weighting, or a different base mode (the 50.31% vs 54.36% baselines differ by base mode), would explain the rise equally well. Separately, "7.31" also appears in Table 1 of the target as the relative Δ of consonant mapping ("Consonant-Mapping 57.16% 7.31%"), so readers will conflate the two.
- Fix: Reword: "the unmapped baseline is 7.31 points higher than the predecessor's audible-base baseline on 16 sessions <!--calc-->; base mode and averaging basis are unstated, and the added sessions come mostly from the best speaker, so corpus growth does not explain the rise <!--calc-->". Avoid the bare "7.31 points" next to Table 1's 7.31% or say "(not Table 1's 7.31% relative)". Use this as the evidence for finding 2.

## 5. MEDIUM: test-data use in the mapping factor and frame classes is understated

- Location: "Where the claims outrun the evidence", bullet 2; Questions 2 and 4; Verdict sentence 3.
- Evidence: Target Sec. 5 step 2: "According to the time alignment, every frame of an utterance is binarily classified"; step 4: "the transformed signal is used for the training and testing process". The only alignment procedure the paper describes is forced alignment against the transcript (Sec. 3.3: "we forced-align the silent EMG data"). The predecessor whose recipe the target extends computes the mapping factor "averaged over all utterances of one session" ([2] Sec. 5 step 2), and Wand 2011 Sec. 2.2 repeats this. A session's utterances include its 10 BASE test sentences. The review asks about this (Question 4) but does not cite the predecessor's wording, which is the evidence that test utterances entered the factor in [2].
- Fix: In bullet 2, state that the only alignment the paper describes uses the transcript (Sec. 3.3), and that the predecessor's factor averages over all utterances of a session, test sentences included ([2] Sec. 5). Unless the target says otherwise, the 11.59% is a result with reference-informed frame classes, and that is the conclusion M12 undoes. Keep the wording factual: "the paper describes no other alignment".

## 6. MEDIUM: the state-of-the-art line omits deciding conditions, and "the lowest" is an unbounded claim

- Location: M03 "**State of the art:**"; `standing.today`.
- Evidence: Wand 2011 Sec. 2.3: "All recognizers were trained on both audible and silent EMG data … a total of 80 training sentences" and "We applied lattice rescoring to obtain the best weighting of language model and acoustic model parameters". That is twice the training sentences of the target, plus LM-weight tuning by rescoring, against 40 silent sentences in the target. EMG-UKA 2014: 32 multi-mode sessions (Table 1), TD10 with 12 LDA dimensions (Sec. 5.1), corpus alignments (Sec. 5.3), "Lattice rescoring is not applied", per-session totals (Table 4 caption). The review gives none of these except "joint" and "24 sessions". "The lowest session-dependent silent result on the same corpus" is an absence claim. `verification_status.open_items[1]` concedes that the same group's 2014 IEEE TBME paper on speaking-mode variability was not compared. That paper is later work on the same corpus and task that may report lower silent WER (unverified).
- Fix: Add to the line the conditions that decide the result: 80 training sentences (40 audible + 40 silent) and lattice rescoring for 47.13%; 32 sessions, 40 silent sentences and no rescoring for 48.29%. Either compare the 2014 TBME paper or narrow the claim to the cited works without an absence word.

## 7. MEDIUM: Herff 2011 is overstated

- Location: "Where the claims outrun the evidence", bullet 5: "cut novices' silent WER by 2.2% to 17.2% relative [9] [later]".
- Evidence: Herff 2011 Sec. 4.5: "The feedback we provided improves recognition accuracy for all but one subject in each of the two modes. For the sil-sentence mode, improvements between 2.2% and 17.2% relative could be achieved." Table 3: Sil-Sent. WERs are 77.8–96%, and speaker 5 worsens (93.9 → 94.9).
- Fix: "cut silent WER for eight of nine novices by 2.2% to 17.2% relative, with absolute WER still 78–96% [9]". The direction still supports the review's point, at near-floor accuracy.

## 8. MEDIUM: authors' own caveat on rounded vowels not credited, and an unflagged "significant"

- Location: Verdict sentence 5; claims bullet 5.
- Evidence: Sec. 4: "Although the effect is less obvious than for bilabial and velar consonants, it can be seen that the silent articulation of rounded vowels is relatively stronger". The review calls the rounded-vowel finding part of "the more durable result" without this concession. Sec. 4 (Fig. 4) also says "The result markedly shows that there is a significant difference between bilabial and velar consonants", with no statistical test. This is the same overreach as "we proved" (Sec. 6), and the review does not quote it.
- Fix: Credit the authors' "less obvious" caveat for rounded vowels (Sec. 4), and add the "significant difference" sentence (Sec. 4, Fig. 4) beside "we proved" in the overreach bullet. Both quotes are verified exactly.

## 9. LOW: the Wand 2011 "first time" claim is reported without the earlier counterexample

- Location: claims bullet 4: "the same group presented joint audible and silent training as new a year later [3]".
- Evidence: Wand 2011 Sec. 4: "We showed for the first time that it is possible to train a recognizer with both audible and silent EMG simultaneously, creating 'mode-independent' models". The review's report of the claim is correct. But the review's own deciding prior [5] (Maier-Hein 2005, Sec. 4.3: "we shared the training data across speech manners from each speaker") pooled the two modes six years earlier.
- Fix: "the same group claimed joint audible and silent training as a first a year later [3] (pooled training appears already in [5])". This keeps the point (the target did not test joint models) without endorsing [3]'s priority claim.

## 10. LOW: M12 "not reported" is justified, but the slot is not declared incidental

- Location: `slots.json` M12; `<slug>.plan.json` (`incidental: []`, M12 under `inherited`); `extra.json` `component_review.incidental`.
- Evidence: Base mode, averaging basis and test-time alignment are unstated (Sec. 5, Table 1). Each one is tied to a named conclusion in the review: the ranking against prior and later work, and the 11.59% gain with selection of the better class on the 10 BASE test sentences. That meets SKILL's M12 condition ("selection on test data", "changes a conclusion"), so the verdict is justified. SKILL step 2 defines a slot with a reviewer's substantive point as `incidental`, but the plan and extra JSON list none.
- Fix: Move M12 to `incidental` in plan.json and extra.json, or state in the slots note which conclusion each missing item undoes (one short clause).

## 11. LOW: body length near the cap, with repetition

- Location: whole body (6,825 of 7,000 characters).
- Evidence: The brief says "do not fill to the cap". The point that the session-wide mapping is missing on the same 22 sessions appears four times: Verdict sentence 3, the M03 verdict line, claims bullet 1 and Question 5.
- Fix: Keep it in the Verdict and claims bullet 1, and drop it from the M03 verdict line. Use the space for the condition fixes in findings 1, 2 and 6, aiming at about 6,000 characters.

## 12. LOW: unmarked reviewer derivation

- Location: Verdict sentence 1 and `short`: "eight months earlier".
- Evidence: Derived from B-INTERFACE (January 2010) and Interspeech (September 2010); neither source states it.
- Fix: Add `<!--calc-->` in the Verdict sentence, or drop the interval and keep the year.

## 13. LOW: the M03 table cell lacks the deciding condition

- Location: 13-components table, M03 State of the art: "47.13% WER, 2011 [3]".
- Evidence: The SKILL state-of-the-art rule asks for the conditions that decide the result. Here they are per-session mean, joint training and 24 sessions.
- Fix: "47.13% WER (per session, joint training, 24 sessions), 2011 [3]" in `slots.json` `sota`.

## 14. LOW: the "new design" boundary is not stated against acoustic ASR adaptation

- Location: Verdict sentence 2; M03 Usual approach.
- Evidence: Class-dependent transforms (regression-class adaptation by phone class) were standard in acoustic ASR long before 2010. The Appendix population is EMG-only, so the 0-of-5 count is correct within its inclusion rule. "A new design" without that boundary could be read as field-wide.
- Fix: "new among EMG recognizers (0 of 5, Appendix)".

---

## Checks that passed (no fix)

- Verified exact against the sources: Table 1 values (61.67, 57.16 with Δ 7.31%, 54.52 with Δ 11.59%); the Δ is relative (4.51/61.67, 7.15/61.67); 7.39 = 54.52 − 47.13; 6.74% (54.36 → 50.7) from [2]; 50.31 → 52.77 from [2]; 16.79% and 92.93% from Wand 2011 Table 1.
- Quotes exact against the target text (ligatures normalised): "specific acoustic models for silent EMG" (Sec. 3.3); the joint-model sentence (Sec. 1); "we proved" (Sec. 6); "averaged over all speakers" (Sec. 5); "up to 11.59% relative" (Abstract). The authors' alignment caveats (Secs. 3.3, 4) are credited to them.
- Overreach on joint models: correct. Sec. 3.3 ends with a "full training run" on silent EMG.
- Audit: 0 of 5 and 3 of 5 match `tally_at_target_time` (prior designs A 2, B 3, C 1, phone-class 0). Known-item recall 3 of 3. All 152 candidate decisions carry non-null pids.
- DOIs: all nine resolve to the stated title, authors and pages: 10.21437/Interspeech.2010-712 (pp. 2686–2689), 10.5220/0002814100220031 (pp. 22–31), 10.21437/Interspeech.2011-241, 10.21437/Interspeech.2014-379, 10.1109/ASRU.2005.1566521, 10.21437/Interspeech.2009-228, 10.21437/Interspeech.2008-661, 10.21437/Interspeech.2009-227, 10.21437/Interspeech.2011-579.
- Chronology: [3], [4] and [9] are correctly labelled [later], and none is used as prior work.
- Format: the standing comes first with numbers; `short` has no slot codes; no pipeline vocabulary before the Appendix; `<!--calc-->` is present on 7.39, 7.31, 7.15, 64.27 and 67.63; the Verdict has 5 sentences.
- Hygiene: no Japanese, no model names (including any reader/model fields) and no banned wording in the review, row, verdict, slots, refs, extra or notes JSON. Words such as "ledger" and "snippet" occur only as script-generated schema fields in the audit, and "inherited" only as the SKILL step-2 schema key in plan.json; neither is published text.

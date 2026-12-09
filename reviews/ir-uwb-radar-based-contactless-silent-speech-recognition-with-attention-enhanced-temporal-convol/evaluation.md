# Evaluator: a language model separate from the writer

Date: 2026-12-09. Target: Lee & Yu, arXiv 2509.26409 v1 (2025-09-30), ICCE-Asia 2025, doi:10.1109/ICCE-Asia67487.2025.11263683.
Checked against: the target source text (wiki arxiv-2509.26409), the source texts of 2312.09572, Wagner 2022, Hameed 2022, Ferreira 2022, M2SILENT 2025, Lip-Siri 2026 (2601.18177), RVTALL 2023, the 2026 SSI review 2603.11877, both topic audits, slots/verdict/row/extra/plan JSON, the published review of 2312.09572, and the DOI registry for all 9 references.

Counts: 4 high, 7 medium, 8 low.

What passes:
- Table I arithmetic: means 74.0% and 91.1%, 19 of 20 sessions favour the network (only session 7, 94% vs 92%), 17.1 points, 26.0% to 8.9% error, 66% relative, fold range 84–98% against 56–94%.
- All 9 DOIs resolve to the stated title, venue, volume and pages.
- Quotes checked and exact: "pronounced", "without vocalization", "primarily relied on hand-crafted features", Wagner's 99.17% and 88.87%, Lee 2023's 88.95% and 44.38%, and M2SILENT's 92.13%. The SoundLip quote cannot be checked because the collection holds no text for it.
- The body before the Appendix is 6,861 characters including the table, and it uses no pipeline vocabulary.
- There is no Japanese in any md or json file. Every audit candidate has a non-null pid. `short` has no slot codes.

---

## H1 (high). The standing category is drawn so that no prior result matches it, and "new best" is a cross-condition comparison
- **Location:** Verdict, first sentence; `verdict.json` `standing` (at_publication "new best", prior_best, basis); `short`; row `position_in_field`.
- **Evidence:**
  - None of the cited priors was measured on the claimed task.
    - The contactless figure, 88.95%, is on 25 words with within-speaker leave-one-out and 4 speakers (2312.09572 Table 2, "FERASEC + DNN–HMM Upper … 88.95"). Its vocabulary and split both differ.
    - The only earlier 50-word held-out-session result is Wagner 2022 at 88.87% (Abstract). Its antennas were attached with adhesive tape (Methods).
  - The review splits these by "contactless" and "voiced". Its own topic population, however, is defined as "contactless, worn or skin-attached" (Appendix inclusion rule). The rules require one setting definition across the standing and the slots, and under that definition Wagner is the matched prior: 50 words, a whole session held out, one radio sensor at the mouth.
  - Against Wagner, 91.1% vs 88.87% is a 2.2-point gap. That is smaller than the target's own fold SD of 3.3% (§IV), and Wagner has 2 speakers × 3 folds. This is "level with the best", not a new best.
  - "Voiced" cannot separate Wagner from the target, because the review's own M04 finding is that the target never states its speaking mode.
  - The standing also omits mSilent: Zeng et al., "mSilent: Towards general corpus silent speech recognition using COTS mmWave radar", PACM IMWUT 7(1), 2023. It is a contactless mmWave silent-speech recognizer on a 1,000-sentence corpus at 9.5% WER, listed as "Healthy (Non-contact)" in 2603.11877 Table II, row [96].
    - The authors' own 2023 paper discusses it: "Zeng et al. [31] reported successful recognition of individual words within 1000 everyday conversation sentences using an FMCW radar" (2312.09572 §IV-D).
    - Without mSilent, the sentence "earlier contactless radar peaked at 88.95%" holds only for isolated closed-set words without a language model, and the text never states that restriction.
- **Fix:**
  - Restate the standing under the population's own setting. Use "level with the best" on 50-word recognition from radio sensing at the mouth with whole sessions held out: 91.1% (one participant) against 88.87% (Wagner, skin-attached antennas, 2 speakers). Say the gap is within the target's 3.3-point fold SD.
  - Then add that it is the first contactless result at 50 isolated words, with no earlier contactless closed-set study at 50 or more words, and that a contactless mmWave system had already recognized words in sentences at a larger vocabulary with a language model (mSilent 2023, 9.5% WER).
  - Drop "voiced" as a differentiator.
  - Update `standing.at_publication`, `prior_best`, `basis` and `short` to match.

## H2 (high). "Today" leaves out Lip-Siri, a contactless word recognizer in this review's own population, and contradicts the same-group review
- **Location:** Verdict, first sentence ("no later contactless study reports a closed set of 50 or more words (Appendix)"); `standing.today`; M06 State of the art.
- **Evidence:**
  - Lip-Siri (arXiv 2601.18177 v1, 2026-01-26) is in the M06 audit as included study `lipsiri26` [concurrent], but the review never cites it.
  - Its abstract: "evaluate it with 15 participants on 340 sentences and 3,398 words … achieves 85.61% accuracy on word prediction and a WER of 36.87%". The system is contactless ("Volunteers lip-read within 50 cm of the backscatter tags", §6), silent, and decodes over a fixed lexicon, which is a closed set far larger than 50 words.
  - The published review of the same group's 2023 paper uses Lip-Siri as the state of the art for M12 ("New users 81.5-85.5% words") and M08. The two reviews now disagree on where the field stands.
- **Fix:** Cite Lip-Siri [concurrent] in the "today" clause and in the M06 State of the art line: 85.61% word accuracy over a 3,398-word lexicon, 15 participants, unseen users tested. Say plainly that the target's 91.1% is on a 50-word set from one person, so it is not the strongest contactless word recognizer today. Keep the numbers consistent with the 2312.09572 review.

## H3 (high). M06 `ahead` under the result rule (b) is not met; M06 should be `standard`
- **Location:** Verdict, second sentence; M06 section, last paragraph ("Verdict: ahead under the result rule"); `slots.json` M06; M06 table row.
- **Evidence:**
  - Rule (b) requires that "on a matched task and condition the paper beats the best prior value, both named with their numbers". The 74.0% is not a prior value. It is the authors' own re-run of their 2023 chain on new recordings, reported only in this paper, with its split and tuning not described.
    - The review says so itself: "The baseline is described only by citation (§III): whether it used the same 16 training and 3 validation sessions, and how either system was tuned, is not stated."
    - A baseline whose configuration the review calls unknown cannot anchor an `ahead`.
  - The 2023 chain is also not the best prior design on this signal. Learned networks on radio sensing existed (Hameed 2022 VGG16 on IR-UWB spectrograms; Wagner 2022 BiLSTM), and none was run on these recordings.
  - By design, a learned network on a minimally processed signal is 8 of 16 prior studies, a tie with engineered features (Appendix). It is not absent from the field.
  - Rule (c) fails too: IR-UWB learned networks predate the target, as the review notes with [5].
  - Once H1 is fixed and the standing is no longer "new best", an all-`standard` result becomes consistent with the rules.
  - The 19 of 20 count and the 17.1-point gain are correct. They show a within-paper effect, not a gain over prior work.
- **Fix:**
  - Set M06 to `standard`, with the reason: the usual design (8 of 16), and a large gain over the authors' own re-run baseline that is not compared with any prior learned network.
  - Rewrite the Verdict's second sentence accordingly.
  - Keep the 74.0% → 91.1% and 19 of 20 facts as evidence that learning beats this group's hand-crafted chain on these recordings.

## H4 (high). Wrong number for Hameed 2022: the radar result is not "about 95%"
- **Location:** M06 section ("a pretrained VGG16 on IR-UWB Doppler spectrograms reached about 95% on vowels with three participants [5]"); claims.md row 9.
- **Evidence:**
  - The 95% is Hameed's Wi-Fi result: "A high classification accuracy of 95% is achieved on the Wi-Fi data utilising neural network (NN) models" (Abstract).
  - The radar figures are in Table 3: VGG16 "Combined 73.44% [with mask] 85.94% [without mask]", per-subject maximum 91.07% (S1, no mask).
  - The abstract's "similar accuracy" is the authors' own wording. The table does not support 95% for radar.
  - The classes are 5 vowels plus a rest posture ("Emp"), spoken aloud.
- **Fix:** "a pretrained VGG16 on IR-UWB (XeThru X4M03) spectrograms reached 85.94% on five vowels plus rest, three participants pooled, without a mask (73.44% with one) (Table 3) [5]".

## M1 (medium). M04 wording misstates §II-A, and the speaking-mode argument is used inconsistently
- **Location:**
  - Verdict, third sentence ("the method says only that the participant 'pronounced' each word (§II-A)").
  - Claims section, first bullet ("The standing holds only for silent words").
  - `short` and row `expert_take_short` ("silent speech is never stated").
- **Evidence:**
  - §II-A also says: "Fig. 1 shows our experimental setup for contactless IR-UWB radar-based silent speech data collection." The Abstract defines SSR as recognition "from non-acoustic speech-related biosignals". So "silent" is stated as a label.
  - What is missing is an articulation instruction, such as 2312.09572's "without vocalization", and any audio check.
  - `not_reported` stays defensible, but "says only 'pronounced'" and "silent speech is never stated" are inaccurate.
  - "The standing holds only for silent words" does not follow. The comparator the standing beats, Wagner, is voiced. If the target's words were voiced, the comparison would be more like-for-like, not less.
- **Fix:**
  - Reword the Verdict to: "the paper calls the recordings silent speech data but never states an articulation instruction or checks for audio (§II-A), unlike the 2023 protocol on the same testbed".
  - Delete "The standing holds only for silent words", or replace it with the point about what changes if the words were voiced.
  - Change `short` to "but whether the words were mouthed or voiced is never stated".

## M2 (medium). The M12 count "10 of 16 within sessions" mixes unclassified studies with classified ones and breaks its own counting rule
- **Location:** M12 table cell "Within sessions and speakers, of 16 (10)"; Appendix M12; `slots.json` M12 matched 10; M12 audit `prior_time_tally`.
- **Evidence:**
  - Of the 10 studies counted (zhu07, freitas14, shin16, rassper21, vmenezes22, hameed22, rvtall23, lee23, rfidmask24, metasurface24), 4 have the split "not stated in component record" in the topic's own design records: zhu07, freitas14, vmenezes22 and rvtall23.
  - Only 6 state a within-session or random split.
  - The Appendix says "a study counts under every split it reports", yet wagner22 ("sessions pooled", 99.17% multi-session) and ferreira22 ("within session") report within-session tests and are not counted there.
  - The lessons require counts to give "the number unclassified".
- **Fix:**
  - Report within-session as 8 of 16 under the stated rule (6 + wagner22 + ferreira22) or 6 of 16 if each study counts once, and say 4 have no split stated.
  - Update `matched` and the table.
  - The `standard` verdict is unaffected.

## M3 (medium). SoundLip rests on its abstract but is counted as a study with source text and used for both the standing and the M12 state of the art
- **Location:** Appendix M06 ("17 prior (16 with source text …)"); Appendix M12 ("state of the art: [4] (Abstract)"); Verdict, first sentence; M12 row; `extra.json` `verification_status.soundlip`.
- **Evidence:**
  - The collection has no record for doi:10.1145/3448087 (no papers/ folder).
  - The 17 prior studies include two without text: leeseo19 (ICCAS 2019) and soundlip21. So "16 with source text" should be 15.
  - soundlip21's front end ("learned") and split ("users and environments held out") come from the abstract alone. It still enters the design counts of 16.
  - `verification_status.soundlip` ("values are taken from its abstract; the paper is cited by DOI") and `conference_version` ("…was not compared with arXiv v1") are process notes in a published JSON value.
- **Fix:**
  - Change the counts to 15 with source text and 2 without (ICCAS 2019, SoundLip).
  - Either keep SoundLip out of the design tallies or label it as classified from its abstract in the Appendix data.
  - Delete the two `verification_status` process notes.
  - Drop "(Abstract)" after [4] in the Appendix, or state it as plain data without the process framing.

## M4 (medium). The M06 state-of-the-art line (M2SILENT) omits its conditions and uses a different setting from the standing
- **Location:** M06 "State of the art" line and table cell "92.13% per word, 41 words, 20 participants [7] [concurrent]".
- **Evidence:**
  - M2SILENT §5.2: "we explored the accuracy of each word from all within-user and cross-user test sets … the mean accuracy of each word is 92.13%". Cross-user here means "a fine-tuned model based on the 10 words from the users", and the words are decoded inside sequences.
  - The figure pools within-user and fine-tuned cross-user sets, on 41 words (fewer than 50), with acoustic sensing.
  - The standing is restricted to radar while this line reaches outside radar, so the review applies two setting definitions.
- **Fix:**
  - State the conditions: pooled within-user and fine-tuned cross-user test sets, words within sequences, 41 words.
  - Choose one setting for the standing and for this line (see H1).
  - With Lip-Siri added (H2), make clear which system is the state of the art for contactless word recognition today and on what measure.

## M5 (medium). Deciding priors are missing from the population although an included study names them
- **Location:** Appendix M06 population (77 records, 22 studies).
- **Evidence:**
  - Lip-Siri (included) names mSilent [26] and TWLip-Seq [27] ("radar-based systems such as mSilent [26] and TWLip-Seq [27] achieve fully contactless lip reading", §1). 2312.09572 names mSilent as well.
  - Neither appears among the 77 records, not even as a study with no source text. The rules ask for the closest comparators and the decoders the cited works point to.
  - mSilent (2023, prior) bears directly on the standing (H1).
  - TWLip-Seq (IEEE Sensors Journal, 2025) has a month I could not establish, so it is "date unresolved".
- **Fix:** Add both as records (no source text, or with source if obtainable). Count mSilent as a prior contactless learned-network study: it changes the contactless learned count from 5 of 10 to 6 of 11 (see L6). Label TWLip-Seq "date unresolved".

## M6 (medium). The §I claim is quoted out of its scope
- **Location:** M06 section ("The claim that earlier IR-UWB recognition 'primarily relied on hand-crafted features' (§I) holds for this group's line, not for the field").
- **Evidence:**
  - The full sentence reads: "Recent IR-UWB-based SSR research includes recognizing words [24], [25] and more comprehensive recognition of vowels, consonants, words, and phrases [26] … Although these studies attained notable results, they primarily relied on hand-crafted features". "These studies" are [24]–[26], the group's own line, so the review rebuts a claim the authors did not make.
  - The broader claim is in §I, p.2: "Unlike previous approaches that rely on hand-crafted features followed by separate classification models, our end-to-end approach learns discriminative representations…". That is the sentence the Hameed and Wagner counterexamples answer.
- **Fix:** Quote the p.2 sentence in full and aim the counterexamples at it. Credit the narrower §I sentence as accurate for [24]–[26].

## M7 (medium). Same-group ICCAS 2019 prior counted but not named
- **Location:** M06 Usual approach ("this group's IR-UWB word studies used engineered features with template or HMM matching [6], [2]").
- **Evidence:**
  - The target cites Lee & Seo, "Word error rate comparison between single and double radar solutions for silent speech recognition", ICCAS 2019, 1211–1214, as [25] among the earlier IR-UWB word studies (§I).
  - The audit includes it as prior `leeseo19` (no source text), but the text and references omit it. The "this group's word studies" sentence therefore covers 2 of the group's 3 earlier word papers.
  - The authors' own sentence covers all three ("they primarily relied on hand-crafted features", §I).
- **Fix:** Add ICCAS 2019 as a reference, labelled as cited by the target (§I, [25]). Support the "engineered features" statement for it with the authors' §I sentence, not with the review's own reading.

## L1 (low). An author's statement is presented as the review's finding
- **Location:** M06 section ("the weakest learned fold, 84%, is above the baseline mean (Table I)").
- **Evidence:** §IV: "Even the lowest performance (84% in Fold 11) substantially exceeds the baseline method's average performance."
- **Fix:** Credit it to §IV, or drop it.

## L2 (low). The "reverses the 2023 case against raw input" sentence cites the wrong 2023 condition
- **Location:** M06 section.
- **Evidence:** The target's input is clutter-removed, cropped to 100 bins and DC-removed (§II-B). The matching 2023 condition is the "Clutter reduced frame set 48.13 40.45" row (2312.09572 Table 3), not raw frames at 44.38%. Both 2023 numbers are on vowels and consonants, not words.
- **Fix:** "It reverses the 2023 conclusion that clutter-reduced frames are ineffective (48.13% on vowels with a DNN–HMM, Table 3), though on words rather than vowels".

## L3 (low). "Efficiency is claimed" overstates §I
- **Location:** Claims section, last bullet ("efficiency is claimed (§I)"); M13 note "Efficiency is claimed for the network (§I)".
- **Evidence:** §I says TCNs in general "have demonstrated effectiveness … while maintaining computational efficiency" [27]. This is a motivation that cites prior work, not a claim about this model.
- **Fix:** "the motivation cites TCN efficiency (§I), but model size and latency are not reported".

## L4 (low). An own-arithmetic mark is missing
- **Location:** What the field needs next, M12 bullet ("chance (2% at 50 words)").
- **Fix:** Add `<!--calc-->` before the full stop of that sentence.

## L5 (low). The contactless count in the Appendix does not match the design records
- **Location:** Appendix M06 ("10 of them contactless"; "5 of the 10 contactless").
- **Evidence:** Among the prior studies with source text, 11 carry `contact: contactless` in the audit design records: luo20, rvtall23, lee23, hameed22, shin16, ferreira22, rassper21, metasurface24, zhu07, freitas14, soundlip21. freitas14 is marked "contactless (ultrasonic Doppler stream among video, depth and EMG)" but appears to be counted with the worn or skin-contact studies (`prior_worn_or_skin_contact` 6).
- **Fix:** Either reclassify freitas14 explicitly as contact (EMG is part of its system) and say so in the Appendix, or report 11. Recompute after M3 and M5.

## L6 (low). Banned or process wording in JSON fields
- **Location:**
  - `plan.json` top-level key "inherited" ("inherited" is on the rules.txt banned list).
  - `row.json` `review_basis` "full_text" and `evidence[].evidence_kind` "full_text".
  - `extra.json` `verification_status` (see M3).
- **Fix:** Rename the plan key if the schema allows it. Leave `full_text` if it is a fixed schema enum. Remove the `verification_status` notes.

## L7 (low). The 2023 vowel and consonant comparison in the row is fine, but `canon_before` should name the 2019 study
- **Location:** `row.json` `canon_before`.
- **Fix:** Mention the three earlier group studies (2016, 2019, 2023) to match M7.

## L8 (low). Reference 7 title
- **Location:** References, item 7.
- **Evidence:** The registered title is "M²SILENT: Enabling Multi-user Silent Speech Interactions via Multi-directional Speakers in Shared Spaces" (with a superscript 2).
- **Fix:** Use "M²SILENT" or "M2SILENT", consistently in md and bib.

---

### Required fixes by impact
1. H1: restate the standing as "level with the best" against Wagner 2022 under the population's own setting, name mSilent, and drop "voiced" as a differentiator.
2. H2: add Lip-Siri to "today" and the M06 state of the art, consistent with the 2312.09572 review.
3. H3: change M06 from `ahead` to `standard` and rewrite the Verdict's second sentence.
4. H4: correct the Hameed radar number (85.94% combined without mask; 73.44% with a mask).
5. M1–M7, then L1–L8.

Unverified outside knowledge:
- mSilent's word-level accuracy. Only the 9.5% WER on 1,000 sentences is taken from 2603.11877 Table II.
- TWLip-Seq's first-public month.
- SoundLip's exact abstract wording, since the collection has no record for it.

# Evaluator: a language model separate from the writer

Review: Moses, Leonard & Chang 2018, J Neural Eng 15(3) 036005 (doi:10.1088/1741-2552/aaab6f). Date: 2026-12-02.
Inputs checked: the review .md, slots.json, extra.json, verdict.json, row.json, en.json, notes.json, claims.md, the four audits, the target text (wiki pmc-10560396-rtsent/source/text.txt, sentence indices below refer to a sentence split of that file), Saitoh 2011 text (isca-saitoh11_avsp), BioKIT text (isca-telaar14_interspeech), the Sereshkeh thesis text (oa-W3088488915), the published sibling review of Moses et al. 2019 (silent-speech-review/reviews/real-time-decoding-of-question-and-answer-..., origin/main), Crossref records for all 8 DOIs.

Gates rerun: check_review.py 0 FAIL / 1 WARN (read budget 10 > 8; partly from reused M12 table priors, partly from new reads, so not covered by the reused-table exemption). Body 6,985 characters. verify_quotes.py 51 found, 0 missing. All 8 DOIs resolve on Crossref with matching titles, authors, volume, issue and pages.

## Claim checks

| Claim | Where checked | Result | Note |
|---|---|---|---|
| Authors' "no published work ... real-time classification of phoneme sequences or entire sentences" (§1) | text s19 | correct | Quoted in full in M13. |
| HMM scheme: "the values of q are already known"; no search | text s106-s110 (§2.6.2) | correct | Eq. 3 is an argmax over ten fixed phone sequences; no Viterbi, no LM, no segmentation. |
| Ten sentences, chance 10%, known onset | s36-s39, s70-s75, Fig. 3 legend s247 | correct with wording fix | Onset: one 1 s beep per block injects a start token, then sentences follow at a constant interval (s70-s73). Not a per-sentence beep. |
| Online 90% (A, direct), 91% (B, HMM); offline 98% (A, HMM), 90% (B, direct) | s126-s127 | correct | |
| "'90% or higher for each subject' (Abstract) mixes modes" | s12, s126-s127 | wrong | Both subjects reach >=90% online (90%, 91%); the abstract claim holds online. See F1. |
| "Accurate real-time speech decoding" (Abstract) | s12 | insufficient quote | The sentence ends "in a limited vocabulary setting"; truncation drops the authors' own qualifier. See F5. |
| 2.64 ms per frame, 10.23 ms per sentence are offline | s122, s134-s135 | correct | The authors state this themselves (§2.7, s122); timings are also from the scheme that was NOT run online for that subject. See F6. |
| Prediction waits for a 2.57 s onset-locked window | s56, s95, s123-s124 | correct, wrong locator | Location is §2.3/§2.6.1/§2.7, not §2.5 alone. |
| Final blocks 50 (A) and 100 (B) trials "(inference)" | s68-s69, s126-s127, s134-s135 | correct | §3 states N = 50 and N = 100 for the simulated final blocks; the inference label and the first author question can go. |
| Duration control: first 0.9 s, >=90% | s119-s121, s132 | correct, condition missing | This is ten-fold cross-validation on all data (offline, §2.7), not an online result. |
| Speaker cues "may have been leveraged" (§4) | s155-s156 | incomplete | Authors also report Fig. S2 confusions gave no evidence of speaker-driven classification (s156). Nine speakers for ten sentences makes speaker almost equal to label. See F7. |
| Saitoh 2011: 50 phrases, 81.6% over 3 speakers, 0.161 s, real time | Saitoh s163, s186-s192, s248, Table 3 | correct | Speaker dependent; five utterances per phrase. |
| Guenther 2009 "within 50 ms"; hit rate 45% to 70% | audit quotes | correct | |
| Leuthardt 2011 68-91% final target accuracy | audit quote | correct | |
| Suppes 1999 27% auditory / 90% visual; 24 or 48 sentences | claims rows 10, 13 | correct | |
| Card 2024 99.6% (50 words, day 1), 90.2% (125,000 words, day 2) | Card abstract | correct numbers, conditions incomplete | No mention of language model, attempted speech, or that output is sentences. See F3. |
| Moses 2019 76% perceived, chance 20%, offline simulation | audit quote; sibling review | correct | Maximum over three participants; the sibling says so, this review does not in M12. |

## Findings, ordered by impact

### F1. must-fix: the "90% or higher mixes modes" critique is wrong
- Location: "Where the claims outrun the evidence", bullet 2; echoed in en.json key_result framing is fine.
- Evidence: Abstract s12: "We observed single-trial sentence classification accuracies of 90% or higher for each subject with less than 7 minutes of training data". §3 s126-s127: A 90% direct "in real-time", B 91% HMM "in real-time". The claim holds on online results alone. The published sibling review also reads the 2018 paper as having "real-time accuracy of 90% or higher for each of two subjects".
- Suggested fix: replace the bullet with the two real overreaches the text supports:
  (a) "The highest observed accuracy in a single block (98% accuracy with subject A)" (§4, s139) is an offline simulation (§3, s126), stated without that qualifier in the Discussion.
  (b) "less than 7 minutes of training data" (Abstract) matches B (about 6.5 minutes, s127); A's 90% followed about 11 minutes (s126). Fig. 3 may show A at >=90% earlier in the sliding window; if the writer cannot locate that, phrase it as a question to the authors rather than a finding.

### F2. must-fix: "State of the art" for M06 and M12 is a later, weaker, offline result
- Location: M06 and M12 "State of the art" lines; table rows M06 and M12; slots.json M06.sota and M12.sota; extra.json topics M06/M12 state_of_the_art.
- Evidence: Moses et al. 2019 reach 76% (best of three participants, chance 20%) "using offline simulations" (audit quote, Methods). It is the group's next paper, not the best decoder or the best online evaluation today. The published sibling review of that very paper uses Card et al. 2024 as the state of the art for M06 and M12. Rule: the state-of-the-art line must be the best result on that slot's step, with deciding conditions.
- Suggested fix: M06: state of the art Card et al. 2024 [later] (online, attempted speech, intracortical, one participant with ALS, language model; 99.6% on 50 words day 1), and keep Moses 2019 as "Later, same group: 76% on perceived questions (best of three, chance 20%), offline simulation" in the paragraph or Appendix. M12: Card et al. 2024 online accuracy (as the sibling), or Moses et al. 2021 online sentence WER 25.6% (sibling ref 8). Relabel ref 9's reference note "Later, same group; comparison" instead of state of the art. Update slots.json/extra.json to match.

### F3. should-fix: Card 2024 lines lack the deciding conditions
- Location: M13 and M07 "State of the art"; table rows M07, M13.
- Evidence: Card abstract quotes give accuracy and vocabulary only. Card's system decodes attempted speech into sentences with a language model; the target classifies heard sentences among ten. Different task, signal, output and guidance.
- Suggested fix: add "attempted speech, sentence output with a language model; not comparable to 10-way perceived-sentence classification (chance 10%)". About 80 characters; see the cut list.

### F4. should-fix: M13 boundary is split between count and verdict, without justification
- Location: M13 usual-approach line, table row M13 ("Formant or cursor output, of 2"), Verdict sentence 1, Appendix preamble and M13 entry.
- Evidence: Appendix preamble: "All topics use one setting: speech decoding from brain signals ...; the M13 question is also checked across all input signals." The M06/M07/M12 populations are brain-only (audits' patterns and inclusion rules). The M13 usual approach is brain-only (2 of 2 formant/cursor), but the verdict "standard" rests on a non-brain precedent (Saitoh 2011) outside that population. Read as a table row, the target differs from 2 of 2 priors yet is "standard". Following the house rule (novelty decided across signals) is fine; what is missing is (i) a one-line justification of why the design counts stay brain-only (the target's step, decoding cortical responses to heard speech, has no counterpart in video or EMG), and (ii) a table row that shows what carries the verdict.
- The any-signal check understates the precedent: "all signals: 11 hits, one prior real-time phrase classifier [2]". In the wiki, BioKIT (Telaar et al., Interspeech 2014, isca-telaar14_interspeech) is an online-capable decoder used for EMG silent speech recognition; it sits in the M13 screen but is excluded only as "non-brain signal" and is not named in the all-signal check. Saitoh 2011 itself cites earlier real-time systems: a real-time small-vocabulary audio-visual ASR prototype (ICME 2003) and a real-time lip-reading system for isolated Korean words (Pattern Recognition 44, 559-571, 2011), labelled here as described through Saitoh's citation (not read).
- Suggested fix: Appendix: "Design counts use the brain-signal setting because no other signal carries cortical responses to heard speech; novelty is checked across signals." Change the all-signal sentence to "at least three prior real-time recognisers outside brain signals: [2]; BioKIT (EMG, 2014; wiki isca-telaar14_interspeech); and those [2] cites (real-time AVSR 2003; Korean isolated-word lip reading 2011)". Table M13 usual-approach cell: "Brain: formant or cursor, 2 of 2; phrases online in lip video [2]".

### F5. should-fix: quote the abstract claim in full
- Location: "Where the claims outrun the evidence", bullet 1.
- Evidence: s12 ends "...to perform accurate real-time speech decoding in a limited vocabulary setting." Rule: quote claims in full; the authors' own qualifier must be credited.
- Suggested fix: "'accurate real-time speech decoding in a limited vocabulary setting' (Abstract) is re-identification of the ten recordings heard in training (§2.2, §2.6.2) ..." The re-identification point stands: the authors state "each presentation of a stimulus uses the exact same audio waveform" (s106), and they themselves note scaling is untested (§4, s151) and that the HMM scheme "can predict stimuli that were not presented during training" (s152), which they never test. Citing s152 strengthens the finding.

### F6. should-fix: speed claim — credit the authors, add the sharper point
- Location: M13 paragraph ("The 2.64 ms ... are offline compute times (§3)") and claims bullet 4.
- Evidence: §2.7 s122: "we measured the amount of time each classification scheme took to perform classifications during offline simulations." So the offline nature is the authors' own disclosure. What the authors do not say: the HMM timing is from subject A (online scheme for A was direct) and the direct timing from subject B (online scheme for B was HMM) (s134-s135). Neither scheme was timed in the subject where it ran online, and display delay is unmeasured.
- Suggested fix: one sentence: "Both timings come from the scheme not run online in that subject (§3; the authors state they are offline, §2.7); display delay was not measured." Delete the duplicate clause in the M13 paragraph.

### F7. should-fix: speaker-identity caveat is the authors', and the stronger point is missing
- Location: claims bullet 3.
- Evidence: s155 (authors' caveat) and s156: "we did not find evidence that speaker identity was driving our classifiers in this task" (Fig. S2, not in the source text). With nine speakers for ten sentences (s155), speaker identity separates all but one pair of sentences, so a speaker classifier would score near the reported accuracies.
- Suggested fix: "Nine speakers for ten sentences (§4) let speaker identity nearly determine the label; the authors' confusion check (Fig. S2) is not a control, and no test holds speaker fixed."

### F8. should-fix: possible missed non-invasive prior, and an unqualified absence statement
- Location: Appendix M13 (thesis "date unresolved") and Appendix M12 ("whose non-invasive part has no prior online speech decoder").
- Evidence: the included 2018 thesis (oa-W3088488915) is Sereshkeh's; its own text cites its chapter as Sereshkeh, Trott, Bricout & Chau, "Online EEG Classification of Covert Speech for Brain-Computer Interfacing", Int J Neural Syst 27(8) 1750033 (doi:10.1142/S0129065717500332; Crossref: record created 2017-06-13, online 2017-11-02, print 2017-12). That is at least [concurrent] and possibly prior (accepted version online June 2017, unverified). It is online binary covert "yes"/"no" word classification: isolated words, so the M13 conclusion (no prior online utterance decoder) is unchanged. Also in the wiki and not in the M13 screen: Chaudhary et al. 2017, "Brain-Computer Interface-Based Communication in the Completely Locked-In State" (pmc-5283652-clisfnirs, PLoS Biol, 2017-01): online fNIRS classification of covert yes/no answers. Its exclusion (answer thinking, not speech imagery) should be stated.
- Suggested fix: replace the thesis entry with the journal paper and its date; change "has no prior online speech decoder" to "has one online covert-word EEG classifier first public in 2017 (binary yes/no), no utterance decoder"; add Chaudhary 2017 to the excluded list with its reason.

### F9. must-fix: extra.json M13 usual-approach counts contradict slots.json and the body
- Location: extra.json topics["M13/real-time-neural-speech-decoding"].usual_approach_at_target_time: n 0, n_confirmed 0; slots.json M13: n 2, matched 2; body "2 of 2".
- Evidence: the audit's prior_time_tally has "continuous formant synthesis" 1 of 2 and "cursor" 1 of 2, and "multi-word utterance" 0 of 2. The design "formants or a cursor, not utterances" is 2 of 2.
- Suggested fix: set n 2, n_confirmed 2 (population 2), or rename the design to "utterance output" with n 0 and change slots.json/body to match. One definition everywhere.

### F10. should-fix: M12 verdict rule not stated; sibling consistency
- Location: M12 section and Appendix M12.
- Evidence: the target reports no interval and no test against chance; one final block per subject (50 and 100 trials, §3). "Behind" would need >=3 comparable earlier online studies; there are 2 (Guenther 2009, Leuthardt 2011). Under the sibling's yardstick (published table, pattern match 134, online accuracy 18, none before 2019) the verdict is also standard. So "standard" is right, but the Appendix must say how the rule is met. Also the sibling's published table text ("online accuracy figure 18 of 134 (pattern match, all later than the target)") reads as if no early study reported online accuracy; this review finds 2 of 2 priors do.
- Suggested fix: Appendix M12: "Behind needs >=3 comparable priors; 2 exist, so standard. The published regex count also misses both priors, as it misses this target." Optionally give the interval the paper omits as reviewer arithmetic, e.g. 45/50 = 90% has a 95% Wilson interval of roughly 79-96% (inference), instead of "no interval".

### F11. should-fix: duration control is offline cross-validation
- Location: M12 paragraph "The duration control is a strength ...".
- Evidence: §2.7 s120-s121: offline testing with 21 values of T, "ten-fold stratified cross-validation ... on all the available data". The review criticises mixed modes elsewhere and should label this one.
- Suggested fix: add "(offline ten-fold cross-validation, §2.7)".

### F12. minor: wording and locators
- M07 "an onset injected from an audio beep (§2.5)": should be "a block-start beep plus a constant onset-to-onset interval (§2.5)". slots.json M04 note "stimulus audio also triggers trial timing" is wrong for the same reason (the beep, s70-s71).
- M13 "a 2.57 s window locked to a known onset (§2.5)": cite §2.6.1 (s95) and §2.7 (s123-s124).
- Verdict "the tightest among earlier sentence-level decoders": the target is not earlier; say "tighter than any earlier sentence-level decoder".
- M12 state-of-the-art line (if kept anywhere): "76% (best of three participants, chance 20%)".
- First question for the authors ("How many trials did each scored block contain?") is answered by §3 (N = 50, N = 100); drop it and drop "(inference)" from the M12 trial counts by citing §3.

### F13. minor: process notes in JSON fields
- extra.json / <slug>.json verification_status.evaluator "pending": update at triage.
- verification_status.open_items "Final-block trial counts (50 and 100) follow from the stated presentation counts": resolved by §3 N values; remove. "The M12 topic reuses the published intracranial table; its published all-years values are kept and the target-date values are stored under keys suffixed with this slug" is pipeline narration; move to the audit or shorten to "M12 table reused (append-only)".
- verification_status.reading "Supplementary figures S1-S2 and the supplementary video are not in the source text": acceptable as an unverified-parts record, but nothing in the body should then rely on Fig. S2 (see F7 wording: attribute to the authors).
- No disclaimers or model names found in the .md, verdict.json, row.json or en.json.

### F14. minor: same-group priors for M13
- Location: Appendix M13 target reference list sentence.
- Evidence: ref 11, Cheung & Chang 2012 (real-time time-frequency mapping), is same-group and has no decoder; audit says it is not in the wiki. The rule asks to count same-group earlier designs; state "same-group prior: Cheung & Chang 2012, real-time mapping, no decoder (described through the target's ref 11)".

## Length budget (body 6,985 / 7,000)

Additions from F1, F3, F5, F6, F7, F11 total about 450-550 characters. Proposed cuts (about 560):
- Verdict: cut "and the tightest among earlier sentence-level decoders (Appendix)" (-66); the M07 section carries it.
- M13 paragraph: cut "The 2.64 ms per frame and 10.23 ms per sentence are offline compute times (§3);" (-78), moved into the rewritten speed bullet.
- M06 usual approach: cut "; all 3 are offline" (-19), already in Appendix.
- M12 usual approach: cut "e.g. a vowel hit rate from 45% to 70% [[3]](#ref-3)" in favour of "(Appendix)" (-40 rendered).
- M12 paragraph: replace "by the counts in §2.5 (inference)" with "(§3)" (-30).
- Questions: drop "How many trials did each scored block contain?" (-45).
- Field needs next: drop the M04 bullet, which restates the authors' own plan in §4 (-85).
- Claims bullet 2: the replacement in F1 is about the same length as the current bullet (0).
- M06 paragraph: shorten "The HMM scheme removes what made the 2016 decoder a recognizer:" to "The HMM scheme drops the 2016 decoder's search:" (-20).
- M13 paragraph: shorten "none of the 36 screened folders and no full-text hit before the target has it (Appendix)" to "no screened study or full-text hit before the target has it (Appendix)" (-15).
- M06/M12 state-of-the-art lines move to Card 2024, shorter than the current Moses 2019 phrasing once the 2019 comparison is moved into one clause (about -60).

## Scores
- Procedure: 7/10. Screens, read set, quotes and DOIs are sound; the boundary split for M13, the M06/M12 state-of-the-art choice, the extra.json/slots.json count mismatch and the unresolved 2017 EEG paper cost points.
- Final text: 6/10. Clear positions and a correct central confound (re-identification), but one critique is factually wrong (F1) and three critiques present the authors' own disclosures as findings (F5-F7).

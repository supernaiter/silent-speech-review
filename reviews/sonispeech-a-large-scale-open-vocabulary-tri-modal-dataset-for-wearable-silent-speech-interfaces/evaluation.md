# Evaluator: a language model separate from the writer

Review: SoniSpeech (arXiv 2608.00803v1, first public 2026-08-01; Proc. Interspeech 2026, 849–854, doi:10.21437/Interspeech.2026-1625). Evaluated 2026-12-09 against the ISCA and arXiv texts of the target, the later text arXiv 2610.15671v1 (2026-10-11), the source texts of the cited works, the four topic audits and the published JSON. check_review.py: 0 FAIL, 1 WARN (10 papers read besides the target, budget 8).

Findings: 18 in total (high 3, medium 7, low 8).

## Checked and correct

- Standing figures: 26.3% silent WER (Table 3, voiced+silent training, greedy CTC, no external LM, §5.1, §6); 1,000 test sentences per mode (§3.2, Table 2); one speaker (§3.3).
- Later paper arXiv 2610.15671, Table 1: 22.2 (160 sessions, no LM), 18.8 (lexicon + 4-gram), 17.1 (Qwen3-4B rescoring), 14.9 (5-model ensemble), all on "the full 1,000-sentence silent test set" (§4). 3.4 + 1.7 = 5.1 points (Verdict) is correct. The 0.8 points for the 20 faulty-microphone sessions is correct (Table 2, 23.6 to 22.8 without channel duplication). Labelling it [concurrent] is correct: 2026-10-11 is 2.3 months after 2026-08-01. No other result on this test set was found, either in the collection or on the web.
- Arithmetic: 22% relative, from 33.7 to 26.3; 9,000 / 7,484 = 1.20; 9,000 × 5.41 s = 13.5 h; 13.5 / 3.6 = 3.76; 28 − 1 = 27. Each sentence carries `<!--calc-->`.
- Comparators: Benster 22.2% (MONA with a 4-gram LM) and 12.2% (LISA) on the Gaddy silent test (Table 3). Gaddy: 3.6 h silent, 9,828 words, 68.0 vs 71.6. SSR7000: 7,484 silent utterances, one speaker. Lee: 26.75 ± 0.99 to 25.14 ± 0.90, 10 seeds, p = 0.002. M2SILENT: 14.22–19.05% cross-user.
- Quote "demonstrates that open-vocabulary wearable SSI is a tractable problem" (§6) is exact. The single speaker, the single quiet environment and the 160/20 train/test sessions per mode (§3.3) are correctly reported. Abstract 34 h vs 34.1 h session time vs 26.7 h valid recordings (§3.4) is correct.
- DOIs: all seven resolve to the right record (Interspeech.2026-1625, Interspeech.2026-2931, 10.63317/2b659u3p6oeh, 10.1145/3706598.3714174, Interspeech.2007-284, 2020.emnlp-main.445). The Crossref record of the target gives Interspeech 2026, pages 849–854, authors Zhang, Liu, Guimbretière, Zhang.
- New rules: no pipeline vocabulary before the Appendix; `short` has no slot codes and leads with the standing; the first Verdict sentence gives the standing at publication and today; body length is 6,701 characters; no Japanese, no tool names and no model names in the .md.

## Findings

### 1. High: the M05 population is not "studies decoding speech from an emitted acoustic signal"
- Location: M05 Usual approach ("Of 28 unique studies decoding speech from an emitted acoustic signal (Appendix), 16 use Doppler features and 12 FMCW or echo profiles"); slots.json M05 (n 28, matched 16); Appendix M05.
- Evidence: the M05 audit candidate list contains at least 13 entries that the review's own inclusion rule excludes:
  - two SSI reviews (arXiv 2603.11877, doi-10.1038-s44460-025-00010-2);
  - a mechano-acoustic sensor review (doi-10.1039-d4nr05145a) and an electrolarynx review (pmc-5484568);
  - B-mode ultrasound (SottoVoce);
  - IR-UWB radar (counted under two keys) and FMCW radar (pmc-8781659-fmcw-radar);
  - EMG nasal-vowel detection (pmc-4466523);
  - a triboelectric mask (pmc-11124924);
  - a perception experiment (isca-svanfeldt05);
  - head-gesture recognition (isca-sasou10);
  - a radar/laser multimodal dataset (arXiv 2303.08295).

  The two voice-activity-detection papers are not speech decoding either. The 16 "Doppler" pids include the review 2603.11877 and the FMCW-radar paper. The audit note shows the 16 and 12 are keyword-match counts over the text, not design counts.
- Fix: filter the population to acoustic-sensing decoders and dedupe versions. Restate the usual design as a design count with its denominator, or as "keyword matches" in the Appendix and plain counts in the body. Then recheck the "other 27" absence sentence against the filtered number.

### 2. High: the M11 "ahead by design" verdict double-counts the M05 novelty
- Location: M11 verdict ("ahead by design: none of the earlier corpora among the 110 ... pairs open-vocabulary silent and voiced sentences with acoustic sensing"); Verdict sentence 2.
- Evidence: without the qualifier "with acoustic sensing", the design is Gaddy 2020's design: parallel silent and vocalized open-vocabulary sentences from one speaker, with 3.6 h silent and 3.9 h vocalized (Table 2 of that paper). The target says it follows this design (§1, §6: "This follows the approach of LJSpeech [7], Gaddy's EMG corpus [3], SSR7000 [10]"). TaL (cited by the target as [5]) also pairs silent and modal speech. The design novelty is therefore the sensor, which is already credited under M05.
- Fix: either set M11 to standard by design, or justify `ahead` under rule (b)/(c) by scale. A scale argument must name the largest earlier silent open-vocabulary corpus of any signal, not only SSR7000 and Gaddy. Change "both ahead" in the Verdict to match.

### 3. High: "7 of 22 ... user-held-out" counts reviews as studies, and the M12 behind verdict uses a different setting from M11
- Location: "Where the claims outrun the evidence" bullet 1; slots.json M12 (n 22, matched 7); Appendix M12; Verdict sentence 4.
- Evidence:
  - Three of the five example pids for the M12 count of 7 are reviews (arXiv 2603.11877, doi-10.1038-s44460-025-00010-2, pmc-5484568-electrolarynx). The inclusion rule says reviews count as keyword matches only.
  - The M12 yardstick is closed-set, multi-user acoustic sensing: Zhu 2007 uses voiced digits, Luo 2020 uses 54 sentences, M2SILENT uses 41 words with per-user fine-tuning.
  - In the open-vocabulary setting the review itself uses for M11, single-speaker corpora with session or text splits are common: 36 of 110, including the Gaddy and SSR7000 benchmarks that the review cites as state of the art. That breaks the one-setting-definition rule.
  - The yardstick ("best comparable work" or "typical of the field") is not stated.
  - The authors state the single-speaker scope themselves and justify it (§6). The §6 conclusion is scoped by it, not undone by it.
- Fix: recount without reviews. State the yardstick. Either judge M12 in the open-vocabulary setting (probably standard, with the single-speaker scope credited to §6) or explain why the closed-set acoustic population is the right comparison. If M12 stays behind, name the conclusion it actually undoes.

### 4. Medium: Luo 2020 is mischaracterized as "54 closed sentences"
- Location: Verdict sentence 1; M05 Usual approach; verdict.json standing.basis ("decoded closed sets only").
- Evidence: the Luo abstract reports "8.4% in speaker-independent and environment-independent settings, and 8.1% for unseen sentence testing". §4.3 describes a leave-one-sentence-out test, "the testing sentences are not included in the training set". The vocabulary is 29 words (§4.1: "A total of 29 words are included in these sentences"), Standard Chinese, recorded on a smartphone with 10 volunteers.
- Fix: "earlier acoustic sensing reached 8.4% WER on 54 sentences from a 29-word vocabulary on a smartphone, and 8.1% on held-out sentences of that vocabulary". The null prior best for open vocabulary still holds.

### 5. Medium: Lip-Siri, an earlier open-sentence result from a minimally obtrusive sensor, is not named
- Location: Verdict; M05 State of the art; "Where the claims outrun the evidence".
- Evidence: Lip-Siri (Tian et al., arXiv 2601.18177v1, 26 Jan 2026; in the review's own M11 population as arxiv-2601-18177-lipsiri) presents "the first Wi-Fi backscatter-based SSI that supports open-vocabulary sentence recognition via lexicon-guided subword decoding". It reports a WER of 36.87% with 15 participants on 340 sentences, using a random 80/20 split plus 3 held-out users (§VI-B). It is neither acoustic nor wearable, so the "first from acoustic echoes" claim survives. It is prior by six days beyond the six-month window. The target's §2.2 says minimally obtrusive SSIs are "universally evaluated on small, fabricated command sets". Lip-Siri contradicts that sentence, and so does Luo's unseen-sentence test.
- Fix: name Lip-Siri as the closest earlier open-sentence result from a minimally obtrusive non-contact sensor, with its conditions. Add the §2.2 overstatement to "Where the claims outrun the evidence", noting that it appeared only six months before the target.

### 6. Medium: the M11 population counts are mislabelled and not dated to the target's time
- Location: M11 Usual approach ("62 name surface EMG, 54 video, 21 ultrasound tongue imaging and 4 acoustic sensing"; "Of the four acoustic-sensing ones, the only earlier decoding corpus is the 54-sentence set"); Appendix M11.
- Evidence:
  - The Appendix says the 4 "acoustic sensing" entries include a depth-sensing study (Watch Your Mouth) and an ultrasound tongue imaging benchmark. Only the target and Luo are acoustic sensing.
  - The 110 include work after 2026-08-01 (arXiv 2608.18114, 2608.20186, 2608.26213, 2609.20839, 2609.21288, 2609.24391, 2609.28988, 2609.36736).
  - The 110 also include reviews (doi-10.1007-s00521-024-10456-z, doi-10.1109-access.2020.3026579, doi-10.3390-brainsci15040336, pmc-13383455) and AVSR and whisper papers without silent material.
  - The usual approach must be judged at the target's time with reviews excluded.
- Fix: in the body, say "2 acoustic-sensing studies (the target and [2])". Restrict the denominator to work first public before 2026-08-01, drop reviews, and report the excluded numbers in the Appendix.

### 7. Medium: the M05 and M12 denominators disagree for the "same population"
- Location: M05 (28) vs M12 bullet and table (22); Appendix M12 ("Inclusion rule: the M05 population").
- Evidence: the M12 audit uses string_match_unique 22. The M05 audit uses population_unique 28, which adds 10 keyword-only folders after deduplication.
- Fix: use one filtered population for both slots, or explain the difference in the Appendix.

### 8. Medium: acoustic-sensing priors from the target's reference list are not named
- Location: M05 Usual approach and verdict; References.
- Evidence: the target cites EchoSpeech [4] (31 commands, eyewear, CHI 2023), HPSpeech [15], EarCommand [16] and ReHEarSSE [17] (silently spelled words from an earable). EchoSpeech is named in the M05 text ("from EchoSpeech, a 31-command eyewear system") but has no reference entry. EarCommand and ReHEarSSE are missing from the population. The population holds HEar-ID (arXiv 2512.16518), which decodes silent spelling with a 27-letter output over 50 words. A letter-level decoder can in principle produce any word, so the M05 absence claim must be bounded to word- and sentence-level decoding of natural articulation.
- Fix: cite EchoSpeech. Name EarCommand and ReHEarSSE through the target's citations, with labels. Bound the "first" claim: "first open-vocabulary word or sentence recognition from articulation (not spelling) by acoustic sensing", with HEar-ID and ReHEarSSE named as the closest spelling-based priors.

### 9. Medium: the "today" values omit the conditions that produce them
- Location: Verdict sentence 1; M05 State of the art; table cells M05, M07 and M11; verdict.json standing.today; `short` ("the same test set now reaches 14.9%").
- Evidence: the 22.2% uses 160 sessions, including the 20 the target discards, plus 104 h of synthetic pretraining and a channel-duplication augmentation (arXiv 2610.15671, Tables 1–2). Under the target's 140-session budget the later system reaches 23.6%, or 25.9% without synthetic data. Verdict sentence 5 calls this [concurrent] work "later".
- Fix: add "with 20 more real sessions and 104 h of synthetic pretraining (23.6% on the target's 140 sessions)". Replace "later took" with "a [concurrent] system took". In `short`, add "with a language model and ensembling" after 14.9%.

### 10. Medium: the standing task gives the corpus vocabulary as the test condition
- Location: M05 State of the art ("26.3% silent WER over 5,356 word types (Table 2, Table 3)"); verdict.json standing.task.
- Evidence: 5,356 is the corpus total. The test set has 1,684 word types, 242 of them unseen in training (§3.4, Table 2).
- Fix: "1,000 test sentences, 1,684 word types, 242 unseen in training; 5,356 word types in the corpus".

### 11. Low: the authors' own "first" claim is not credited to them
- Location: Verdict sentence 1; M05 verdict.
- Evidence: the authors make the claim in the abstract ("the first benchmark for this task"), in contribution 3 (§1) and in §5.1 ("To our knowledge, this is the first time open-vocabulary WER has been reported for an unobtrusive acoustic-sensing SSI").
- Fix: "The authors' claim to the first open-vocabulary result for acoustic sensing (§5.1) holds against ..."

### 12. Low: the M12 table cell is not like-for-like
- Location: table, M12 state of the art ("14.22–19.05% cross-user [8]"); M12 audit state_of_the_art.timing "later".
- Evidence: M2SILENT tests a 41-word set (Fig. 10), with cross-user values after fine-tuning on 10 words per new user (§5). It is CHI 2025, so it is prior work, not later.
- Fix: "14.22–19.05% cross-user, 41 words, 10-word per-user fine-tuning [8]". Correct the timing in the audit JSON copy.

### 13. Low: the M03 table cell lacks its condition
- Location: table, M03 state of the art ("25.14% WER, 10 seeds [7]").
- Evidence: the value is the ASR WER of speech synthesized from silent EMG on the Gaddy benchmark ([concurrent]), not a recognizer WER.
- Fix: "25.14% ASR WER of EMG-to-speech output, Gaddy silent test, 10 seeds [7] [concurrent]".

### 14. Low: the M13 choice is not in the paper
- Location: table, M13 ("Glasses tethered to laptop").
- Evidence: §3.1 describes a Teensy 4.0 back-end and video from "an integrated laptop camera". It does not mention a tether.
- Fix: "Glasses with Teensy back-end; video from laptop camera".

### 15. Low: the speaker is an author of the paper
- Location: "Where the claims outrun the evidence" bullet 1; M12.
- Evidence: §3.3 says the speaker is "a single non-native yet fluent English speaker (an author of this paper)". Utterances with disfluencies were re-recorded.
- Fix: add "an author of the paper" where the one-speaker point is made. It bears on how far 26.3% transfers.

### 16. Low: process wording remains in the published JSON
- Location: <slug>.json and extra.json: component_review.topics.M05 and M12 usual_approach.note ("full-text pattern counts ..."); verification_status.evaluator ("11 of 13 findings applied, 2 rejected against the source text", which also describes the old evaluation).
- Evidence: the lessons ban "full text" and process notes in JSON fields.
- Fix: "keyword counts over the topic population: ...". Reduce verification_status.evaluator to a neutral dated line, or update it after this triage, without "source text".

### 17. Low: the Luo reference is preprint-only
- Location: References [2].
- Evidence: the entry gives only arXiv 2011.11315 (2020). The audit snippet mentions a journal venue. The published version and venue were not confirmed here.
- Fix: check the archival version and add it if one exists.

### 18. Low: the reading budget is over
- Location: gate WARN, 10 papers read besides the target against a budget of 8.
- Evidence: the WARN is not caused only by reused tables.
- Fix: accept it with a reason in the hand-off, or drop a non-deciding read, such as the second record of the target.

## Required fixes by impact
1. Filter the M05 and M12 populations and recount (findings 1, 3, 7).
2. Re-judge M11: standard by design, or ahead only with a scale argument against the largest earlier silent corpus (finding 2).
3. State the M12 yardstick and use one setting with M11, or change the verdict (finding 3).
4. Correct the Luo characterization and name Lip-Siri and the acoustic-sensing priors from the target's reference list. Bound the "first" claim to natural articulation, not spelling (findings 4, 5, 8).
5. Add the training conditions to the "today" figures and the 1,684/242 test vocabulary to the standing (findings 9, 10).
6. Make the remaining wording and JSON fixes (findings 11–17).

Scores: procedure 6/10, final text 7/10.

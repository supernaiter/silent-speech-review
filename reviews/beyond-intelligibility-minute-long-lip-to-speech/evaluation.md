# Evaluator: a language model separate from the writer

Review: Beyond Intelligibility: Minute-Long Lip-to-Speech (Yuasa, Nishizawa, Kataoka, Morishima; arXiv 2612.12748v1, first public 2026-12).
Checked against the target's text and PDF tables (Tables 5–9, S13, S15, S16, S26, S31, S32; Secs. 2.3, 6.1–6.6, 7, B.3, B.7, D, E, F, G, I, M), the cited works' sources, the four appended topic tables (compared with origin/main c7afa80) and the published reviews in silent-speech-review.

Severity counts: 2 major, 8 moderate, 7 minor (17 findings).

What holds: the offline headline-ratio point (AlignDiT Fi-loss 9.8 against 5.3, ratio 0.54; the paper itself calls AlignDiT "the best other system" offline, Sec. M); the M06 counts for streaming (7 keyword matches, 0 after the design check); 347 of 360 clips within 2 s at RTF 0.564 (Table S26); AlignDiT RTF 1.50; M12 figures (11.6% against 7.1%, CI of the difference [+2.1, +7.9]; 4.3% against 6.0% on short clips; 12.5% against 13.4% in dialogues, Sec. 6.5); the Table 5 changes (−47% and −70% in C); the chronology window (prior before 2026-06, [concurrent] 2026-06 to 2027-06) and every cited work's dates (all prior); all DOIs and arXiv ids (AlignDiT 2504.20629 and 10.1145/3746027.3754577 resolve; LipGER and MISP-Meeting DOIs match the source records); the four reused topic tables are append-only (no published key, value, list item, `tally` field or `read_fulltext` entry changed or removed; only keys suffixed with this slug and new `read_fulltext` entries added); body 6,998 characters, 0 FAIL in the format gate.

---

## 1. Major: "without the LLM the cascade trails AlignDiT" misreads the paper's own comparison

- Location: Verdict sentence 3; M06 section, paragraph after State of the art ("so the synthesis stage adds no content gain over the closest prior"); slots.json M06 note "Trails AlignDiT without the LLM."; linkedin.txt sentence 3.
- Evidence: offline, C3LS without the LLM has WER 17.34% against AlignDiT's 16.11%, but lower Fi-loss (9.4 against 9.8) and lower C (2.33 against 2.61); only Fl is worse (2.11 against 1.93) (Table 6 no-LLM row; Table S31 AlignDiT row). The WER gap is traced by the authors to the recognizer: "With Auto-AVSR, ours without the LLM is already below AlignDiT offline (15.14% against 16.11%) ... The WER of AlignDiT thus partly reflects its lip reader rather than its synthesis" (Sec. M; Table S13). The review's sentence cites Fi-loss 9.4 against 9.8 as if it showed trailing, and concludes the opposite of what the swap shows. The value 9.4 is in Table 6, not Table S31.
- Fix: Verdict: "...without it the cascade matches AlignDiT, the closest prior design, reported only in the appendix." M06: "Without the LLM, C3LS trails AlignDiT offline in WER (17.34% against 16.11%) but not in Fi-loss (9.4 against 9.8; Tables 6, S31), and with AlignDiT's lip reader it leads (15.14%, Sec. M)." (+9 characters). slots M06 note: "Matches AlignDiT without the LLM." linkedin sentence 3: "...without the LLM it roughly matches AlignDiT, the closest earlier design, which the paper reports only in its appendix, and the headline ratios ... leave AlignDiT out." Add Table S13 / Sec. M to notes.json.

## 2. Major: M07 rests on the wrong deciding prior; the target's own VSR-correction citations are missing

- Location: M07 Usual approach ("LipGER among them [3]", "EMG silent speech uses it too [4]"); Verdict "predates it in lip reading"; slots M07 note "Predated in lip reading [@ghosh2024lipger]"; Appendix M07 "Read in full".
- Evidence: LipGER corrects audio ASR N-best lists with lip-motion conditioning (audio-visual recognition), not lip-read text. The target itself cites LLM correction of VSR output, "Language models correct ... VSR output [58, 84, 94]" (Sec. 2.3), and compares against two of them in Table 9. All three are prior and present in the source collection: Liu et al., "Leveraging Large Language Models in Visual Speech Recognition: Model Scaling, Context-Aware Decoding, and Iterative Polishing", APSIPA ASC 2025, arXiv 2506.02012 (first public 2025-05), which adds contextual text to guide LLM decoding and refines LLM output iteratively, the closest prior to passage-context correction; VALLR, ICCV 2025, arXiv 2503.21408 (2025-03), LRS3 18.7% with an LLM; DLLM-VSR, EMNLP 2026, arXiv 2605.28456 (2026-05, prior by one month), 19.4%. None is named or read. For the silent-speech precedent, [4] is a weak single case (the published review of it rates M07 behind); the published review of Benster et al., arXiv 2403.05583 (LLM merge of several decoders' outputs), is closer to C3LS's several-window-decodes input, and the published review of [4] counts LLM rescoring or correction in 50 of 382 non-acoustic text decoders. The topic entry's own design check already lists further VSR and AVSR correctors (arxiv-2510-13281-twoheads, arxiv-2512-20032-vallrpin, arxiv-2501.04038).
- Fix: read Liu et al. 2025 (add `read_fulltext` role prior and notes entries) and replace the LipGER clause: "...named in at most 20 of 542 prior studies, with context-aware LLM decoding and iterative polishing among them [n]" (+ VALLR if space allows); replace [4] with Benster et al. or keep [4] but cite the 50-of-382 figure from its published review. Change the slots M07 note to the new deciding prior. The verdict stays standard.

## 3. Moderate: M07 state of the art is not like-for-like

- Location: M07 State of the art; table M07 row.
- Evidence: 15.53% is the LRS3 per-utterance prompt with the 2nd–5th N-best candidates and score gaps (Table S16, Table 9), not the passage-level component the section is about; it uses a hosted frontier LLM, whereas 17.6% (USR 2.0) uses no external LM. The target's Table 9 itself gives the same-condition comparators: VALLR 18.7% and DLLM-VSR 19.4% with an LLM. "web-trained" is not stated in the paper (Sec. H instead tests LRS3 exposure with newly written text) and is not marked as inference.
- Fix: "...17.6% (USR 2.0, 2026) [5]; with an LLM, VALLR reaches 18.7% [n]; C3LS's per-utterance N-best correction reaches 15.53%, 2.59 points below its own reproduction (Table 9)." (+18). Drop "web-trained".

## 4. Moderate: Verdict "each is new to lip-to-speech" is wrong for M06 and M12, and M12's verdict rests on results

- Location: Verdict sentence 2; M12 "Verdict: standard; the gain holds in one of three conditions."
- Evidence: the Appendix counts 14 prior video-to-speech studies naming a lip-reading-to-TTS route, LipVoicer [2] already conditions on lip-read text, and the topic entry notes Hegde et al. 2022 runs the cascade as a baseline; only streaming is new for M06. For M12, SLD-L2S [8] already scores meaning-level similarity (Appendix); what is new is testing a content measure against listener ratings. The Verdict says each component "predates it in lip reading, audio-visual recognition or enhancement", but the M12 section names no such prior; its stated reason is a result ("the gain holds in one of three conditions"), against the rule to judge the protocol. The target cites the evaluation priors itself (SemDist [45], G-Eval [56], FActScore-style judges, Table 4, Sec. 2.2).
- Fix: Verdict: "All four are standard: what is new to lip-to-speech (Appendix) predates it in lip reading, audio-visual recognition or speech evaluation." (−16). M12: "Verdict: standard, since LLM and semantic content scoring predate it in ASR and NLP evaluation (Sec. 2.2); the gain over WER holds in one of three conditions."

## 5. Moderate: the "14 prior" lip-reading-to-TTS count cannot be traced

- Location: Appendix M06 ("Lip-reading-to-TTS route named in 14 prior studies"); M06 Usual approach ("at least 137 of 151"); slots M06 matched 137; extra.json `usual_approach_this_review` ("151 minus 14 keyword matches").
- Evidence: the dated-count entry appended to the M06 topic table for this slug records `lipread_text_to_tts` = 0 prior, 0 [concurrent], 0 date unresolved, while its `design_checks` text describes prior matches ("name the lip-reading-to-TTS cascade mostly as an alternative or a baseline"). The only nearby published figure is "at most 15 that name predicted or lip-read text" over all 165 studies (M07 table `tally`). No record yields 14 prior.
- Fix: rerun the count and store the prior figure and its pids in the appended entry, or replace 14/137 with the figure that is recorded (and its tier).

## 6. Moderate: headline-ratio bullet misses the streaming inconsistency and the authors' reason

- Location: first bullet of "Where the claims outrun the evidence"; Verdict sentence 4.
- Evidence: the abstract's streaming comparator, 18.4% (LipVoicer), itself misses the deadline ("LipVoicer cannot keep pace (RTF 13.0), so its streaming row ignores the 2-s deadline", Table 6 note), the same reason the paper gives for setting AlignDiT (RTF 1.50, 95% of windows late) aside (Table S31 caption; Sec. M). Measured the same way, AlignDiT's streaming Fi-loss is 10.1 against 9.9. The bullet gives −0.20 [−0.72, +0.33] without saying AlignDiT misses the deadline, which the authors state.
- Fix: "...and in streaming the 18.4% comparator also misses the 2-s deadline (Table 6), so excluding AlignDiT (Fi-loss 10.1 against 9.9) for that reason is inconsistent." Pay for it with finding 7.

## 7. Moderate: the "about 39 responses" bullet presents the authors' caveat as a finding and overstates it

- Location: third bullet of "Where the claims outrun the evidence".
- Evidence: the authors report the figure and its resolution themselves: "A single rating per one-minute clip, about 39 per condition and setting, resolves differences of roughly 0.3 points" (Sec. E). The dialogue leads (0.52–1.95 offline, 0.39–1.46 streaming) exceed that and are tested with Holm-adjusted one-sided p ≤ .041 over 29 listeners and 11,832 ratings (Sec. 6.4; Table S8).
- Fix: delete the bullet (−116 characters).

## 8. Moderate: the development-clip bullet omits the held-out confirmation

- Location: fifth bullet of "Where the claims outrun the evidence".
- Evidence: the authors disclose the overlap ("Tables 6 and S11 report every clip, so they include the development subsets", Sec. F) and confirm the chosen LLM input on 60 clips not used for any selection: 17.48% without the LLM to 11.99% with it (Table S15). The 0.14-point figure is the margin to the runner-up setting, i.e. selection barely matters.
- Fix: "- Settings were chosen on 30 or 90 of the 360 test clips (Sec. F); 60 held-out clips confirm the LLM gain (17.48% to 11.99%, Table S15)." (+9)

## 9. Moderate: the LLM-robustness evidence omits the open-weight result

- Location: M07 evidence paragraph ("three LLMs land at 12.70–13.09%").
- Evidence: an open-weight 35B model lowers WER by 1.3–1.5 points against 4.1–5.5 for the hosted LLM on the same inputs, and by 0.39 points on LRS3; the authors conclude "The correction stage therefore depends on the strength of the LLM" and note that the hosted model version cannot be pinned (Sec. G; Table S15; Sec. 7).
- Fix: "three hosted LLMs land at 12.70–13.09%, an open-weight one far higher (Sec. G)," (+47).

## 10. Moderate: same-group priors are not reported

- Location: Appendix (no same-group entry); M04 row ("Mouthing untested"); "What the field needs next" M11 bullet ("add mouthed speech").
- Evidence: Morishima's Waseda group has earlier distinct designs in the source collection, none cited by the target: Kashiwagi, Tanaka, Feng, Morishima, "Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning", Interspeech 2023, arXiv 2305.14203, which bears directly on the mouthed-speech gap the review recommends testing; Yoshinaga, Tanaka, Morishima, "Audio-Visual Speech Enhancement With Selective Off-Screen Speech Extraction", arXiv 2306.06495 (2023); Mitsumori, Kashiwagi, Tanaka, Morishima, cross-lingual data selection for low-resource audio-visual ASR, Interspeech 2025. Kataoka (AIST) appears in the collection only as a cited author of 3D-CNN work, with no speech design of his own. None of these is a lip-to-speech design, so no verdict changes.
- Fix: one Appendix line: "Same-group priors: 3 distinct earlier designs (Morishima group: silent-versus-voiced VSR 2023, audio-visual enhancement 2023, audio-visual ASR data selection 2025), none lip-to-speech; none for Kataoka." Optionally cite Kashiwagi et al. in the M11/M04 recommendation.

## 11. Minor: state-of-the-art values attributed to [8] belong to other systems

- Location: M12 State of the art ("SLD-L2S (2026) adds SpeechBERTScore (best 0.8306 on LRS3)"); table M12 and M06 cells "[[8]] ...".
- Evidence: in SLD-L2S Table 1, 0.8306 is V2SFlow's D-BERT (SLD-L2S itself: 0.8284), and 20.62% is LipVoicer re-scored. The M06 prose names LipVoicer; the M12 prose and both table cells do not.
- Fix: "(best 0.8306, V2SFlow, on LRS3)"; table cells "V2SFlow in [8]" and "LipVoicer in [8]" if the cell width allows.

## 12. Minor: locations and credit to the authors

- Location: M06 ("Fi-loss 9.4 ... Table S31"); last bullet ("validated on LLM-written edits (Sec. 7)"); second bullet ("the authors decline a per-length reading"); fourth bullet ("Table 9; corpora in Sec. B.3").
- Evidence: 9.4 is in Table 6; the edits "are one-word substitutions written by one LLM" in Sec. D (Sec. 7 has the judge caveat); the authors' statement that Table 5 gives no per-length error comparison is in Sec. B.7; training corpora are in Sec. B.3 only, and the authors already caveat that the A-group recognizers are "trained on more data than the end-to-end systems ... so these trends do not separate the design from the recognizer" (Sec. M).
- Fix: correct the locations ("Sec. D", "Sec. B.7", "Sec. B.3; the authors note it, Sec. M"); no length change beyond a few characters.

## 13. Minor: M11 verdict reason not stated

- Location: M11 section, last sentence; table M11 usual-approach cell.
- Evidence: the section says none of 151 prior video-to-speech studies scores items of 30 s or more, then "Verdict: standard." with no reason. Under the one-setting definition this review applies in M07 (lip reading and audio-visual recognition count), MISP-Meeting [9] (2025, long-form audio-visual meeting transcription with manual references) makes the test unit prior, so standard is consistent with the rule; the sentence must say so. The target's Table 2 of audio-visual benchmarks omits MISP-Meeting, a citation the authors miss. The usual-design count "GRID 55" covers one corpus, not sentence-level items as a whole.
- Fix: "Verdict: standard, as MISP-Meeting predates the unit." (+35). Optionally note the missing citation in the M11 field-needs bullet.

## 14. Minor: a script identifier in verification_status

- Location: extra.json `verification_status.quotes`; the same value in beyond-intelligibility-minute-long-lip-to-speech.json.
- Evidence: the value begins with a gate-script identifier followed by a colon, a process note in a published JSON value.
- Fix: "all target and comparator quotes match the source text".

## 15. Minor: lip-reading LLM-correction figure differs from a published review

- Location: M07 Usual approach and Appendix ("at most 20 of 542").
- Evidence: the published review of "Read My Lips" (arXiv 2611.33117, [concurrent] to this target) reports LLM correction of N-best lists in 7 of 539 prior sentence-level lip-reading studies after its design check; this review gives a keyword upper bound of 20 of 542. Both can stand, but the reader sees two figures for the same population.
- Fix: state in the Appendix that 20 is before the design check, or give the checked figure; optionally label "Read My Lips" [concurrent] as LLM context use in lip reading.

## 16. Minor: a cited lip-to-speech cascade from the target's reference list is not mentioned

- Location: M06 Usual approach.
- Evidence: the target cites FlexLTS [59] (Liu, Yang, Shan, Chen, "content-accurate lip-to-speech synthesis with optional lip reading", EMNLP 2026; no arXiv version found), a lip-to-speech system with a lip-reading text route. By venue date it is [concurrent], so it cannot be a missed prior, but the review should label it if mentioned.
- Fix: optional and not needed for the verdict; if space allows, "FlexLTS [concurrent] also routes lip-read text (cited by the target as [59])". Leave out if no room.

## 17. Minor: linkedin.txt must follow the corrected positions

- Location: linkedin.txt sentence 3.
- Evidence: format holds (English, 3 sentences plus link line, correct URL https://nao-ki-mura.com/r/linkedin/reviews/beyond-intelligibility-minute-long-lip-to-speech, 3 hashtags, not promotional), but "without the LLM it trails AlignDiT" repeats finding 1.
- Fix: apply the wording in finding 1.

---

Length of the body (now 6,998 of 7,000): findings 1 (+10), 3 (+18), 4 (−16), 6 (about +120), 7 (−116), 8 (+9), 9 (+47), 13 (+35) and the M07 prior replacement in 2 (about +63) add about +170. Cut to match: delete the Questions bullet "How much do Table 6 values vary over LTTS seeds?" (−51; the single seed is already in the M03 row and the authors state it, Sec. I); shorten the second findings bullet to end at "(Table 5; Sec. B.7)" (about −40); shorten finding 6's addition to "the 18.4% comparator also misses the deadline (Table 6)" (about −60); drop "and EMG silent speech uses it too [4]" if [4] is replaced in the Appendix only (about −40).

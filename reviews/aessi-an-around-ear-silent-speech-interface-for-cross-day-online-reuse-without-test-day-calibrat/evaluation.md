# Evaluator: a language model separate from the writer

Date: 2026-11-30. Target: arXiv 2609.21436v1 (wiki pid arxiv-2609.21436; source/aessi_preprint.pdf and aessi_preprint_text.txt, 26 pages). I checked the review against the source text, the rendered PDF (Table 2 on p. 8 and Table 4 on p. 17), the three audit files, notes.json, the wiki texts of the named and candidate priors, Crossref, and two external full texts (Gaddy 2022 thesis, EECS-2022-68; Kapur et al. 2018 AlterEgo, IUI). I did not edit the review.

## Verified without finding

- 92.24% holdout (Abstract; §4.1; Table 4 "AESSI (ours) 92.24 ± 3.81", six participants, three seeds 42/123/456, §3.7). Chance is 4.00% (§1).
- 98.00% live: 245 of 250 trials, five participants x 50, at least 21 days later (§3.11, §4.5); per participant 46/50/50/50/49.
- H/G sweep (§4.3): H=1 13.29→73.62; H=2 35.07→88.58; H=0, G=full (LOPO) 68.44.
- Margins: 92.24−41.67 = 50.57 (Abstract, §5.3); 74.16−41.67 = 32.49 (§5.3); ATCNet 41.67 ± 12.59 is the best baseline in Table 4.
- Seed 42 only, and the live model includes the LODO-held-out session (§3.11). Impedance not rechecked (§3.11).
- Table 2 (rendered layout): 44 sessions, 27 shielded / 17 meeting room; targets P002, P003, P004, P015, P018, P024 have at least 3 sessions; P003 has 10 (5/5). No inter-session day counts anywhere (§3.2, §3.7, Table 2).
- §5.3 concession and §5.7 limits (sources not separated; fixation cannot rule out non-articulatory movement) are quoted correctly in substance.
- MCRP without Aug 74.16→89.67 (§4.2); branch ablation drops 0.13–0.58 (§4.2, §5.2).
- Priors: Metzger 2023 "froze the classifier" at day 40, 96.8% over 19 sessions, 26 NATO code words plus 4 hand-motor targets. Luo 2023: 90.59% median, 3 months, 35 sessions, no recalibration. Chen 2023 HD-sEMG: 97.17 ± 1.53%, 33 phrases, per-subject 60/20/20 split. Wadkins 2019: test data from the same session, real-time testing after training. Inoue 2025 (Interspeech): pooled pretraining with "reasonable zero-shot calibration performance" on novel-participant and new-day patient data.
- Audit counts match the text: 17 prior decoders, 9 online (8 intracranial + SilentSpeller), 8 offline (7 non-invasive + 1 intracortical), 8 non-invasive with 1 online, 1 pooled (Inoue 2025). M06: 54 studies; HMM 30, CTC 16, attention 9, sentence-as-class 1 (pattern match, all years). The same filtered population appears in both audits.
- All DOIs resolve on Crossref with matching titles and pages (Inoue JNE 23(2) 026027; Inoue Interspeech 2025 5603-5607; Meier SENSORS 2025; Wand 2011 295-300; Chen TNSRE 31 2069-2078; Luo Adv Sci 10(35) 2304853; Metzger Nature 620 1037-1046; SilentSpeller CHI 2022; Yan Interspeech 2024 432-436).
- [concurrent] labels: SilentWear (arXiv 2603.02847, 2026-03) and Inoue JNE (Crossref accepted manuscript 2026-03-19, online 2026-04-07) both fall inside the ±6-month window around 2026-09, at its edge. I found no earlier preprint of the JNE paper, so the labels are correct.
- No Japanese characters, model names or process disclaimers in the .md, .json, .row.json, .bib, refs or verdict.

## Findings

### 1. Major: the filtered population leaves out non-invasive later-session decoders, so the M03/M12 counts are wrong
- Location: Verdict ("16 of 17", "Among the 8 non-invasive prior decoders"); M03 and M12 "Usual approach"; table rows M03 (16) and M12 (7); Appendix M12/M03; slots.json n/matched.
- Evidence: The M12 inclusion rule covers "speech or language decoders (any signal, invasive or not)" tested on a later session with no test-day labels. Several wiki papers meet that rule but are missing, and three of them sit in the M03 candidate list with no decision recorded:
  - isca-aminidigehsara22_interspeech: radar headset, 5 speakers, 8 sessions each with antennas "dismounted and remounted"; "data from a single session were left as the hold-out test set". Offline, own-user.
  - pmc-8913675-sfcw-radar (Sci Rep 2022): inter-session accuracy 88.87% on 50 words, 2 speakers, antennas reattached. Offline, own-user.
  - pmc-8781659-fmcw-radar (Sensors 2022): "data from the first session ... used for training, while data from the second session ... for testing". Offline.
  - Gaddy 2022 thesis (target ref [10]): sEMG with "each session ... recorded on a different day", and four entire held-out test sessions at 41.3–47.3% WER (§4.3.3). Offline. The audit lists it under `outside_ledger_named_by_target` but leaves it out of the counts without giving a reason.
  - Diener et al., session-independent array-based EMG-to-speech (cited by isca-botelho20 as [9]): check whether it is in the wiki.
- Effect: there are at least 12 non-invasive priors, not 8, with 1 online, and at least 20 of at least 21 decoders are own-user. The direction of every verdict holds, but each stated count and denominator is wrong. `matched` in slots.json must be a design count over the correct population.
- Fix: add these studies, record an include/exclude decision for each of the 41 M03 candidates and the target's references, recount, and update the Verdict, the M03/M12 text, the table, the Appendix, and slots.json.

### 2. Moderate: "best non-invasive prior is 54±7%" is not the best
- Location: M03 "State of the art", second sentence.
- Evidence: The SFCW radar study (2022) reports 88.87% inter-session on 50 words, offline, 2 speakers. Wand & Schultz 2011 [5] reports 21.93% WER on 108 words over unseen sessions, which is a different metric. SilentSpeller [4] reports 87% live (character accuracy, with an n-gram LM).
- Fix: name the best non-invasive later-session result with its conditions (signal, speakers, vocabulary, chance, offline or live, metric), or drop "best". "AESSI's 92.24% ... leads non-invasive values" compares a 25-class task at 4% chance with 8-class tasks at 12.5% chance. Give both chance levels, or say "higher, on a different task".

### 3. Moderate: the absence claim "the only skin-electrode decoder ... with a later-day live test" does not deal with MindSpeak (target ref [37])
- Location: Verdict sentence 3; M12 closing sentence; verdict.json; row `position_in_field`.
- Evidence: Target §2.2: "MindSpeak combined holdout evaluation separated by date with a real-time interaction prototype [37]". This is EEG with skin electrodes, from the target's own reference list. It is neither in the population nor named in the review. It is a 3-page ACM MM 2025 demo and not open access, so it is unresolved, not excluded.
- Other candidates I checked found no counterexample. Gaddy thesis §4.3.4: the real-time prototype is qualitative ("The model was able to generate speech when used in this way") and is not a later-day evaluation. Kapur 2018 AlterEgo: 80/20 random split, and the live test measured latency only, in the same session. Tang 2025 headphone textile EMG (arxiv-2504.13921): random 80/20 split. Tattoo sEMG (s41528-021-00119-7), the laryngectomy sEMG pilot (pmc-13537912) and the EMG/EEG sentence system (s25196168): no later-day live test. The concurrent cvos-ssi (strain, online reattachment) is correctly excluded as concurrent.
- Fix: read MindSpeak, or name it as unresolved in verification_status and bound the sentence to "in the Appendix population". After finding 1, the claim must refer to the recounted population.

### 4. Moderate: the reasoning for "standard" is stated backwards for M03, and unclearly for M12
- Location: Verdict sentence 2 ("Both are standard across signals: 16 of 17 prior decoders ... with a model from the user's own earlier sessions"); table M03 row.
- Evidence: AESSI pools other users' sessions, so it departs from the 16-of-17 own-user design. M03 is standard only because a read prior already has the pooled design (Inoue 2025 [2]), which rules out "ahead". It is not standard because it matches the usual approach. M12 is the same case: it departs from the usual offline later-session test (7 of 8 non-invasive), and it is standard only because 9 priors already run live later-day tests. Keeping "standard" under the one-setting, any-signal rule is correct. Upgrading M12 to "ahead" on a skin-electrode boundary would need a justified narrower setting and a resolved finding 3, so do not upgrade.
- Fix: rewrite as "AESSI departs from the usual own-user design (n of N), but pooled pretraining scored zero-shot on new-day data precedes it [2], so standard." Put the same logic in the M03/M12 slot notes.

### 5. Moderate: the M06 usual approach contradicts its own audit
- Location: table M06 "Usual approach: Sentence-as-class"; M06 "Usual approach" prose ("classifying the window is the natural choice").
- Evidence: The audit's usual design is HMM decoding (30 of 54). Sentence-as-class has 1 of 54, and these are all-years mention counts, not counts at the target's time. The "natural choice" judgement has no count behind it. The component the paper changes, the four-branch encoder, is not the audited topic.
- Fix: make the table field match the audit (e.g., "HMM named (30 of 54, pattern match, all-years mentions)", with matched null if there is no design count at the target's time). Say that sentence-as-class departs from it and that the verdict is standard because the branch contribution is not supported (0.13–0.58 points, §5.2).

### 6. Minor-moderate: the authors' statement is paraphrased wrongly
- Location: M06, "the authors claim none is important (§5.2)".
- Evidence: §5.2 says: "We do not claim that any individual branch is particularly important." Declining to claim importance is not a claim that no branch is important.
- Fix: "the authors decline to claim any branch is important (§5.2)".

### 7. Minor: the concession in §5.3 is given a wider scope than the authors gave it
- Location: "Where the claims outrun the evidence", bullet 2 ("the authors concede the gaps may reflect this (§5.3)").
- Evidence: §5.3 concedes "the original models' intended tasks and the adaptations required here", with InoueNet and SpeechNet filtering as examples. It does not concede the lack of augmentation, MCRP or tuning. Those come from §3.8 and Appendix A and are the reviewer's point.
- Fix: separate the authors' concession (task and adaptation mismatch, §5.3) from the reviewer's confound (no Aug, MCRP or tuning, §3.8, App. A).

### 8. Minor: "41 other-user sessions" is wrong for two targets
- Location: M03 "Usual approach", last sentence.
- Evidence: §3.9: "34 sessions for P003, 40 for P018, and 41 for each remaining target user". The 43 source sessions per fold in §3.7 include the target's own history.
- Fix: "34–41 other-user sessions".

### 9. Minor: SilentSpeller's 87% has no metric or LM condition
- Location: M12 "Usual approach".
- Evidence: SilentSpeller Table 1 lists "SilentSpeller Live ... 321 words C87%", which is character accuracy in live text entry with n-gram language models. It is not a closed-set classification accuracy like AESSI's 98%.
- Fix: "87% character accuracy in live text entry with a language model (321-word phrase set)".

### 10. Minor: the live-test sentence reads as a defect when the issue is that a different model was tested
- Location: Verdict sentence 4; verdict.short ("The 98% live figure uses retrained models"); row expert_take_short.
- Evidence: §3.11 trains the live model before the visit on all history, which is normal deployment practice, and the test itself is prospective with independent targets. The real gap is that the live result belongs to a different model (one more session, seed 42 only), so it cannot validate the LODO estimate, and no replay of the LODO model is given (§4.5).
- Fix: "the live test scores a different model (all history incl. the LODO session, seed 42) and so does not validate the 92.24% estimate", and the same in verdict.short.

### 11. Minor: MCRP has no field comparison
- Location: M03 section.
- Evidence: MCRP is half of the M03 change (masked teacher-representation pretraining, following data2vec, §3.5). The topic audit covers only session handling and pooling. Masked or self-distillation pretraining is common in EEG and biosignal pretraining.
- Fix: add one sentence naming the lineage (data2vec, as the authors cite it, §3.5) as inherited, or add a small topic. Do not leave MCRP looking novel by default.

### 12. Minor: same-group prior missing
- Location: Appendix "Same group"; M03 closing sentence.
- Evidence: Target ref [35] (Xu, ..., Chen 2026, "The impacts of temporal autocorrelations on EEG decoding", BSPC) is an earlier EEG-decoding methods paper by the same group. It underpins the paper's within-session versus cross-session argument (§2.2).
- Fix: count it among the same-group priors (as methods, not a speech decoder).

### 13. Minor: process narration in the Appendix
- Location: Appendix M03 and M06: "(published table, reused)"; M12: "merged with the 41 candidates of the M03 topic".
- Fix: drop "(published table, reused)". Describe the population by its rule, not by how it was assembled.

### 14. Minor: length
- Location: body before the Appendix.
- Evidence: My count is 7,001 characters, with citation links as [n] and the 13-components table included, so the body is at or just over the 7,000 limit. Fixes 1–5 will add text.
- Fix, cuts available:
  - Delete "The authors' earlier decoders are listening studies [9], [10]." from M03 (about 70 characters); it is repeated in the Appendix.
  - Shorten "AESSI adds a prospective live test 21 or more days later." It repeats the Verdict.
  - In the M06 "State of the art" line, drop "AESSI's held-out-session 92.24% is not comparable" and keep the split condition.

## Summary by severity
- Major: 1 (population incomplete; counts wrong).
- Moderate: 2 (best non-invasive prior), 3 (MindSpeak unresolved for the "only skin-electrode" claim), 4 (reason for "standard" stated backwards), 5 (M06 usual approach contradicts its audit).
- Minor: 6–14.
- Verdicts: "standard" for M03, M12 and M06 is right under the one-setting rule. M12 should not be raised to "ahead".

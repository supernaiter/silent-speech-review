Evaluator: a language model separate from the writer

# Evaluation of the revised review: Silent versus modal multi-speaker speech recognition from ultrasound and video (isca-ribeiro21_interspeech)

Date: 2026-12-11. Checked: the review .md, verdict.json, slots.json, <slug>.json, the three topic audits, and notes.json against the target text (wiki `isca-ribeiro21_interspeech/source/text.txt`, the Interspeech 2021 version, pp. 641-645, which matches the cited article). Comparators re-read at the relevant passages: Beeson & Richmond 2023 (Table 1-2, Sec. 5.1), Petridis et al. 2018 (Tables 1-2, Sec. 4), Janke et al. 2010 B-Interface (Sec. 2-3), Wand & Schultz 2014 (Sec. 5), Wang & Hahm 2015 (Sec. 3), Florescu et al. 2010, Hueber & Bailly 2016 (abstract), Li et al. 2019 (Table 2), TaL corpus paper (Sec. 5), Kimura et al. 2020. All DOIs checked against the DOI registry and all arXiv ids against arXiv; every one matches its title, venue and year. check_review: 0 FAIL, 1 WARN (read budget); verify_quotes: 106 found, 0 missing; body 6,951 characters.

Correct and confirmed: all target numbers in the body (Table 1 values, 1,374 and 106 test utterances, 82/81 speakers, r = -.009 and -.1682, the modal-WER rises 39.34 to 39.79, +2.42, +1.58), the <!--calc--> arithmetic (23.06; 9.7% and 24.7% relative), Beeson 2023 values (47.15/26.87, 62.60, 1,179 utterances, best LM weight, R² = 0.060), Wand & Schultz 2014 (34.9 to 30.2%, paired one-tailed t-test, SPEC adaptation / BASE test), Wang & Hahm 2015 (leave-one-subject-out over 5 talkers), Li 2019 (6.17%), Janke 2010 (8 speakers, 50 sentences, 108-word test vocabulary), chronology (target arXiv v1 2021-02-27; TaL arXiv v1 2020-11-19 correctly [concurrent]; Beeson [later]). The M04 `ahead` survives my counterexample hunt: I found no earlier study (any signal) that tests a modal-trained sentence recognizer on silent speech with more than 8 speakers.

## Findings

1. **major. The M03 usual-approach count is a keyword count presented as a design count.**
   Text at fault: Verdict "(f)MLLR or speaker adaptive training appears in 11 of 15 earlier adaptation studies (Appendix)"; M03 "**Usual approach:** (f)MLLR or speaker adaptive training in an HMM recognizer, 11 of 15 earlier adaptation studies on non-acoustic signals"; table cell "(f)MLLR or speaker adaptive training, of 15 earlier adaptation studies (11)".
   Evidence: the audit key `usual_approach_at_target_time_<slug>` has tier "keyword match (main text)", and `filtered_population_<slug>` itself says "Keyword matches over the main text, upper bound." The per-study labels show that keyword presence, not design, was counted: isca-kim17g_interspeech is labelled "deep CCA feature transform; fMLLR and Procrustes keywords present", and isca-abdelaziz17b / isca-sari18_avicar are labelled "Kaldi SAT/fMLLR keywords" / "fMLLR keywords". Two of the 15 (isca-huang05e, isca-sari18_avicar) are audio-visual recognizers that use audio, although the inclusion rule limits the population to recognizers that decode from non-acoustic signals. slots.json records `matched_tier: "pattern match (keyword, main text; prior studies)"`, but the rendered table shows "(11)" like the confirmed counts in M04 and M06.
   Fix: classify the design of each of the 15 from its method section. Drop the audio-visual systems or justify keeping them. Report the confirmed fMLLR/SAT count with its denominator. If that is not done, remove the number from the Verdict and the M03 opening and write "(f)MLLR/SAT is the usual adaptation in HMM recognizers for these signals, e.g. [9]", with `matched` set to null.

2. **major. The M04 usual-approach count is circular and does not describe the field's usual approach.**
   Text at fault: M04 "**Usual approach:** an overt-trained decoder applied to silent speech without retraining and reported as a degradation, in 11 earlier studies"; table "Overt-trained decoder applied to silent speech, of 11 earlier studies (11)"; Appendix "Usual design: overt-trained decoder applied to silent speech and reported as a degradation, 11 of 11 prior (confirmed)."
   Evidence: the inclusion rule admits only "decoders trained only on overt speech and applied to silent ... speech", so 11/11 is the inclusion criterion restated. It is not a share of comparable studies. The review's own priors show the usual way to obtain a silent recognizer: Janke 2010 [4], Wand 2011 [13], Florescu 2010 [6] and Petridis 2018 [5] all also train on silent data, and in each the overt-trained model is a baseline. So the paper's design (modal-only training, silent test) is a minority design within silent-test recognizers, not the default.
   Fix: define the population as decoders evaluated on silent articulation. Count how many train on silent data, on overt data only, or on both, and give the denominator. In the M04 opening, state the usual approach as the majority design from that count, and state the departure as "modal-only training at 82-speaker scale". Set `n`/`matched` to match.

3. **minor. The LM question is already answered by the paper's own wording.**
   Text at fault: "The bigram LM is trained on a superset of the corpus prompts (Sec. 3.3); only acoustic training is said to exclude test prompts."; Question "Does the bigram LM contain the test prompts?"; slots M07 note "Test-prompt inclusion not stated."; <slug>.json evaluation_limits "LM prompt superset not stated to exclude test prompts".
   Evidence: Sec. 3.3 says the LM is "trained on a superset of the prompts used to record the TaL corpus". The test sentences are TaL recording prompts (Sec. 3.1), so a superset contains them. Beeson 2023 also builds its LM from "all the possible sentences found in the TaL corpus" (Sec. 4).
   Fix: state it as a finding: "the bigram LM contains every test sentence (Sec. 3.3), a closed-set LM shared by [2]". Note that absolute WERs are therefore optimistic but the two systems remain comparable. Delete the question and update the M07 note and evaluation_limits.

4. **minor. Petridis 2018 numbers are conflated.**
   Text at fault: "the largest prior cohort, 53 participants, classified 10 digits or 10 phrases from video and lost 8.5 points from normal to silent [5]".
   Evidence: 53 participants is the digits set, where normal-to-silent drops 68.0 to 59.7 (8.3 points; Table 1, Sec. 4). The 8.5-point drop (69.7 to 61.2, Table 2) is for phrases, recorded from 39 participants.
   Fix: "53 participants for 10 digits (8.3-point drop) and 39 for 10 phrases (8.5 points) [5]".

5. **minor. Concurrent overt-to-silent studies are missing, one of them on the same corpus and cited by the target.**
   Text at fault: Appendix M04 "11 prior studies included ... [21] is [later]", which lists no concurrent work except [8].
   Evidence: (a) Zhang, Richmond, Ling, Dai, "TaLNet: Voice reconstruction from tongue and lip articulation with transfer learning from text-to-speech synthesis", AAAI 2021 (published Feb 2021), is the target's ref [29]. Sec. 3.3 cites it: "A degradation when training on modal speech and testing on silent speech was also observed on a speech reconstruction task [29]". It is a multi-speaker TaL system and fits the M04 inclusion rule, which admits synthesis (Toth 2009, Janke 2017 are included). It has no folder in the collection, so name it as "cited by the target as [29]". (b) Gaddy & Klein, "Digital Voicing of Silent Speech" (arXiv:2010.02960, v1 2020-10-05) has a direct-transfer baseline: an EMG model trained on vocalized speech and tested on silent sentences (Table 4: 88.8% vs 3.6% WER). Both studies fall in the ±6-month window and are [concurrent]. Neither undoes the `ahead`: they are judged against prior work only, Gaddy is single-speaker, and TaLNet is synthesis.
   Fix: add both as [concurrent] in the M04 Appendix line. Add one clause in the M04 section, e.g. "Concurrently, TaLNet reported the same modal-to-silent degradation for TaL speech reconstruction (cited by the target, Sec. 3.3) and [Gaddy & Klein] for single-speaker EMG."

6. **minor. The M06 usual approach uses an all-years count rather than practice at the target's time.**
   Text at fault: "GMM-HMM on compressed ultrasound and lip features, 10 of 16 earlier ultrasound recognizers; 4 had moved to DNN-HMM".
   Evidence: in the audit's `decisions_<slug>` for M06, all 9 GMM-HMM systems up to 2011 come from the Hueber/Cai/Denby line, while every included recognizer from 2017 to 2019 (Ji 2017, Tóth 2018, Li 2019, plus Liu 2016) is DNN-HMM, apart from SottoVoce. Tatulli 2017 uses CNN features with GMM-HMM. Rules: judge the "usual approach" at the target's time, never with all-years counts. Kimura et al. 2020 (end-to-end, the target's ref [11]) is in `concurrent_included` but the M06 text does not mention it.
   Fix: "By 2017-2019 the usual design was DNN-HMM (4 of the 5 recognizers from 2016 on; GMM-HMM 10 of 16 over all years)". Add Kimura 2020 as [concurrent] end-to-end work. Keep `standard`.

7. **minor. The Verdict quotes only the smallest adaptation gain.**
   Text at fault: "The unsupervised-adaptation claim rests on a 0.37-point TaL80 gain".
   Evidence: on TaL80, unsupervised adaptation gives -1.96 on raw features and -0.37 on fMLLR features (Table 1). The body later gives the full range (0.37 to 3.36).
   Fix: "rests on 0.37- to 1.96-point TaL80 gains (0.48 to 3.36 on TaL1), measured on the adapted test set with no repeated runs".

8. **minor. The `short` speaker count does not match the test set.**
   Text at fault: verdict.json/expert_take_short "70% vs 40% WER on 82 seen speakers".
   Evidence: the 70.21/39.79 TaL80 test sets cover the 81 TaL80 speakers. 82 is the training count, which includes TaL1 (Sec. 2, 3.1).
   Fix: "on 81 speakers, all seen in training".

9. **minor. "Best on this corpus" needs a task qualifier.**
   Text at fault: Verdict "today the best on this corpus is 47.15% silent against 26.87% voiced".
   Evidence: Zheng et al. 2023 (arXiv:2304.05574, in the collection) report 43.11% WER on TaL silent speech. That is a different task (speech reconstruction scored by an external recognizer, with silent data used in training), so it does not displace Beeson, but the unqualified "best on this corpus" invites the comparison.
   Fix: "today the best silent-sentence recognition result on this corpus is 47.15% ...".

10. **minor. The `ahead` rests partly on a deciding prior read only at the matching passage.**
    Text at fault: M04 "The closest prior sentence design used 8 EMG speakers ... [4]"; Appendix "Read at the matching passage: [4], [5], [8]".
    Evidence: rules require that no verdict rest on a paper that has not been read. Janke 2010 [4] is the deciding prior for the "more than 8 speakers" boundary. I confirmed its speaker count and design at Sec. 2-3 (eight speakers, 1-6 sessions each), so the conclusion holds, but notes.json should record a read of [4].
    Fix: record the read of [4] (Sec. 2-4) in the M04 audit's read entries.

11. **minor. verification_status in <slug>.json contains process notes.**
    Text at fault: "independent_evaluation": "earlier version evaluated; this revision (standing, M04 verdict) not yet evaluated"; open item "Include decisions for M03 and M06 candidates outside the earlier topic populations are title-level".
    Evidence: the writer lessons forbid process notes in JSON. The "title-level" note also concedes that some include decisions behind the M03/M06 counts were not made from the papers, which reinforces finding 1.
    Fix: remove both entries. Resolve the open items: pages 641-645 are confirmed by the text, and the LM item is answered by finding 3.

Count: 11 findings (2 major, 9 minor).

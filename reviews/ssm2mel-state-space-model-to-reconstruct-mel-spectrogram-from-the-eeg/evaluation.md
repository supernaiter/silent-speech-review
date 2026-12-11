Evaluator: a language model separate from the writer

# Evaluation: SSM2Mel review (arXiv 2501.10402)

Sources checked: target arXiv 2501.10402v1 (`source/text.txt`, all pages incl. Tables I-IV and references); ConvConcatNet arXiv 2401.04965v1 (fetched); HappyQuokka arXiv 2305.06806v1 (fetched); DMF2Mel arXiv 2507.07526 v1 (fetched) and v3 (collection); HFFN-ID IJCAI 2026 (collection); FESDE arXiv 2406.08644 (collection); cross-attention WaveNet Interspeech 2024 (collection); arXiv API first-public dates; Crossref for all nine DOIs; the two audit files; `check_review.py` length rule.

Confirmed correct (no action): all nine DOIs resolve to the cited titles, authors and pages (incl. 10.1109/ICASSP49660.2025.10888785, 10.1109/ICASSPW62465.2024.10627006). ConvConcatNet Table 2 four-fold means are 0.050475, 0.05795, 0.063225, so Table I's 0.050/0.058/0.063 match to three decimals. DMF2Mel Table 1 SSM2Mel rerun 0.066/0.041/0.0577 and DMF2Mel 0.074/0.048/0.0653 are correct, and the score equals 2/3·stories + 1/3·subjects. (DMF2Mel's text gives "0.0125, 0.01 and 0.007" for the held-out-subject scores, but these are DMF2Mel's margins over each baseline, so using 0.041 from the table is right.) HFFN-ID 0.0723 vs 0.0692, 6.88M, 44149.62 s, 80/10/10 split are correct. FESDE does use S4 layers in its EEG encoder (Sec. 2.1.1) and tests unseen subjects. HappyQuokka's one-hot "seen individuals" conditioner is correct. Quotes checked against the target: "for the first time", "may be attributed", "preliminary", "training (80%), validation (10%), and testing (10%)", 0.068 vs 0.069, "Electrocorticography", "imagined speech", and the Table III/IV values. Body length by the checker's rule is 6,764 characters. No pipeline wording appears before the Appendix. `short` has no slot codes. The M12 section is justified because it undoes the named 38%/state-of-the-art claim.

## Findings

1. **Major — DMF2Mel is labelled [concurrent] but is [later].**
   Text at fault: "under DMF2Mel's 0.074 and 0.048 [[3]] [concurrent]" (Verdict); "DMF2Mel (2025) [concurrent]" (M12 and M06 State of the art); "[concurrent]" in ref 3; `timing: "concurrent"` in both audits' `state_of_the_art`; `standing.today`; Appendix "[concurrent] 2024-07 to 2025-07".
   Evidence: arXiv API gives 2507.07526v1 published 2025-07-10T08:15Z. The target's v1 is 2025-01-03, so the +6-month bound is 2025-07-03. DMF2Mel is one week outside the window. The month-level window in the Appendix ("to 2025-07") hides this.
   Fix: relabel DMF2Mel [later] everywhere (md, refs.json, audits' new keys, verdict.json). Write the window with day precision: prior before 2024-07-03, [concurrent] 2024-07-03 to 2025-07-03, [later] after. Recount the Appendix tally (prior 11, [concurrent] 4, [later] 7 becomes [concurrent] 3, [later] 8 if DMF2Mel was among the 4).

2. **Major — the source of the baselines and a "seen-subject" split are stated as facts, but they are inferences, and the review leaves out counter-evidence.**
   Text at fault: "the 0.063 it beats is ConvConcatNet's 520-model ensemble scored on unseen subjects and stories" (Verdict); "copied unseen-subject baselines" (M12 row and slots.json `choice`); `short`: "set against unseen-subject baselines on a seen-subject split"; "Table I sets a seen-subject score against unseen-subject baselines" (Verdict, M12 heading).
   Evidence: (a) The target never names a source for its baselines. Its Questions section itself asks "Were the Table I baselines rerun … or taken from ConvConcatNet's cross-validation?", which contradicts "copied". (b) Table I's HappyQuokka 0.052 is not in ConvConcatNet Table 2. HappyQuokka 2023 reported only envelope results (0.1895 within-subjects, 0.0976 held-out), so at least one Table I baseline was produced elsewhere, probably by the authors. The review quotes "0.050, 0.058 and 0.063" and drops 0.052. (c) The same group's DMF2Mel Table 1 lists VLAAI 0.05 and HappyQuokka 0.052 as "re-implemented in this study" on held-out stories. Its envelope columns repeat SSM2Mel's Table II exactly (HappyQuokka 0.185, SSM2Mel 0.208). So 0.050 may be the group's own held-out-stories run, not ConvConcatNet's number. The same overlap supports the seen-subject reading of SSM2Mel's split, but the review should say that this is the basis.
   Fix: write "Table I's VLAAI and ConvConcatNet values match ConvConcatNet's four-fold unseen-subject means to three decimals<!--calc-->; the paper does not say whether they were rerun, and HappyQuokka's 0.052 has no counterpart there." State the seen-subject split as an inference from the ESM's need for each test subject's ID (Sec. II-B) and from DMF2Mel's held-out-stories values. Change the `choice` to "Own 80/10/10 split, unit unstated; baselines of unstated origin". Soften `short` to "on a split that appears to include test subjects in training".

3. **Major — an unseen-subject score on one split is called "level with" scores on a different test set.**
   Text at fault: "Matched, SSM2Mel scores 0.041 on held-out subjects [[3]], level with the 0.0420 [[2]] and 0.0413 [[6]] that placed first and second in the 2024 challenge on its own unseen-subject test." Also `standing.basis`: "on held-out subjects level with the 2024 challenge winners".
   Evidence: DMF2Mel's "held-out subjects" are 15 of the 85 training-release subjects listening to stimuli from the training set (DMF2Mel Sec. 6.1). The challenge test uses 20 other subjects, and all stimuli except AB1 are unseen (ConvConcatNet Sec. 2.3). These are different subjects, different stimuli and a different scorer. The rules forbid treating numbers from different protocols as like-for-like.
   Fix: delete "level with … challenge" from the M12 section and from `standing.basis`. If it is kept, state the conditions instead: "0.041 on DMF2Mel's 15 held-out subjects (training stimuli); the 2024 challenge test (20 new subjects, new stimuli) was won at 0.0420 [2]; the two are not on one test set."

4. **Major — the M12 count does not use the declared single population, and its wording does not match its own set.**
   Text at fault: "3 of 4 earlier mel or MFCC decoders of heard speech test subjects absent from training" (Verdict, M12); the Appendix says "One population for M06 and M12" but then "Prior decoders with mel, MFCC or waveform output: 4".
   Evidence: M06 uses 11 prior decoders; M12 narrows to 4 without a stated reason. FESDE (one of the 3) outputs a waveform, so "mel or MFCC" does not describe the set. On the full 11-study population the condition is also met by VLAAI (26 holdout subjects), HappyQuokka (held-out-subjects test, 0.0976) and the three mel decoders, so at least 5 of 11. The verdict still holds, but the count and its denominator must follow the stated rule. HappyQuokka and the 2023 challenge also ran a within-subjects test, so a seen-subject test was an accepted condition. The deficit is the missing unseen-subject result, not seen-subject testing as such.
   Fix: report the M12 count on the 11-study denominator (classify all 11 and list any that are unclassified), or justify the 4-study restriction in the Appendix. Write "mel, MFCC or waveform". In the M12 section, say that the behind verdict rests on the absence of any unseen-subject result, since seen-subject tests were also standard (HappyQuokka [5]).

5. **Major — absence claims rest on audits with no recall sample.**
   Text at fault: "none of the 11 uses a selective state-space layer (Appendix)" and Appendix "selective state-space layer 0 (confirmed)". Both audits have `"recall_sample": []` and `known_item_recall: null`.
   Evidence: the rules require absence or novelty claims to carry the full-text step with a recorded recall sample over the whole collection. Neither audit has one.
   Fix: run the full-text keyword step with synonyms ("Mamba", "selective state space", "S6", "state-space model", "SSM") over the whole collection. Record the recall sample and known-item recall under new slug-suffixed keys, and report them in the Appendix.

6. **Minor — "520-model ensemble" misdescribes the 0.063.**
   Text at fault: "ConvConcatNet's 520-model ensemble scored on unseen subjects and stories" (Verdict, `standing.prior_best`).
   Evidence: ConvConcatNet trained 130 models per fold. The 0.063 is the mean of four 130-model fold ensembles (Table 2), and 520 is the total across folds.
   Fix: "the mean of four 130-model fold ensembles<!--calc-->".

7. **Minor — HFFN-ID's runtime is described as training time.**
   Text at fault: "HFFN-ID later timed SSM2Mel's training at 44149.62 s with 6.88M parameters"; the M13 note says "44149.62 s training".
   Evidence: HFFN-ID calls it "running time" / "Runtime" (Sec. 5, Table 2) and does not say it is training time.
   Fix: "HFFN-ID later reported a running time of 44149.62 s and 6.88M parameters for SSM2Mel".

8. **Minor — the score weighting is attributed to the challenge without a source.**
   Text at fault: "DMF2Mel … reports both conditions with the challenge weighting"; the audit metric says "challenge-style score".
   Evidence: DMF2Mel's Eq. 19 defines the 2/3 + 1/3 weighting as its own and does not attribute it to the challenge.
   Fix: "with a 2/3 held-out-stories, 1/3 held-out-subjects weighting (Eq. 19)".

9. **Minor — the review uses the same VLAAI row it argues is cross-condition.**
   Text at fault: "an all-Mamba model scores 0.051, level with VLAAI's 0.050 (Table IV)" (Verdict).
   Evidence: the review argues that Table I's VLAAI 0.050 comes from ConvConcatNet's unseen-subject folds. Table IV repeats the same 0.050, so "level with VLAAI" is the cross-condition comparison the review criticises.
   Fix: "all-Mamba 0.051 against all-MHSA 0.057 and the hybrid 0.069 (Table IV), barely above the table's VLAAI row".

10. **Minor — a prior decoder cited by an included study is missing.**
    Text at fault: the Appendix prior list (11 studies).
    Evidence: DMF2Mel [32] cites Van Dyck, Yang and Van Hulle, "Decoding auditory EEG responses using an adapted WaveNet" (ICASSP 2023, "Sea-Wave"). This is a neural envelope-regression decoder from the 2023 challenge, scored on within-subject and held-out-subject sets, and first public in 2023, so it is prior. The inclusion rule says works described by included studies are screened, and it is not in the 322 candidates.
    Fix: screen and include it (WaveNet backbone, so the M06 denominator becomes 12, and the M12 count changes if finding 4 is applied). The verdicts are unchanged.

11. **Minor — the M03 state of the art leaves out the same-group successor that keeps subject IDs.**
    Text at fault: "**State of the art:** HFFN-ID (2026) [later] extends subject-ID modulation to 0.0723".
    Evidence: DMF2Mel keeps a subject-ID ESM ("w/o ESM 0.069", Table 2) and reaches 0.074 on held-out stories and 0.048 on held-out subjects. It is the only successor that reports an unseen-subject number with ID conditioning, which bears on the review's question about unseen IDs.
    Fix: add "DMF2Mel [later], same group, keeps ESM: 0.074 held-out stories, 0.048 held-out subjects [3]", with the split named for each number.

12. **Minor — the Appendix contains a process note.**
    Text at fault: "M03 (no audit): the subject-identity precedent is …".
    Evidence: process notes are banned in published text.
    Fix: "M03: the subject-identity precedent is …".

Count: 12 findings (5 major, 7 minor).

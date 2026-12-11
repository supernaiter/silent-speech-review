Evaluator: a language model separate from the writer

Evaluation of the revised review of MultiDiffNet (arXiv:2511.18294v1, first public 2025-11-23), 2026-12-11.
Version check: the wiki source text for this paper (both folders) has the arXiv v1 PDF with SHA-256 2c767e06..., title and authors as in the review. Gate rerun read-only: check_review.py 0 FAIL, 0 WARN, body 6,863 characters. Every DOI and arXiv id in the reference list matches its title, venue and year (Crossref and the arXiv API). Numbers checked against the target: Table 1, Appendix Table 2, Tables 13 and 17, Sec. 3.3, 4.1, 4.3, 4.4, D.1. Numbers checked against the comparators: Sharon 2020 Sec. 4 and 5.1, Saha 2019 Table 5, Panachakel 2019 Table I, Diff-E Table, ensemble-diffusion Sec. 4, Van Dyck 2026 Table 2, Carvalho 2024 Sec. 2.

## Findings

1. **Major: a stronger earlier subject-independent 11-class KARA ONE result is missing from the standing, the M12 count and the Appendix.**
   Text at fault: "stood below the best earlier result on subjects absent from training, 35.82% under leave-one-subject-out over all 14 subjects [2]" (Verdict; same in `standing.prior_best`, `short`, M12 "State of the art", Appendix "11-prompt accuracy on subjects absent from training 1 [2]").
   Evidence: Hernandez-Galvan, Ramirez-Alonso and Ramirez-Quintana, "A prototypical network for few-shot recognition of speech imagery data," Biomedical Signal Processing and Control 86:105154 (2023), is a prior KARA ONE decoder reported at 91.5% on the 11-class task under subject-independent meta-training and meta-testing. A later paper cites this result (Zhang, Ding and Chen, APSIPA ASC 2025, p. 1645 and its comparison table: "A prototypical network (CNN+GRU) independent 11-class 91.5%"). The M12 topic audit already holds this work: it appears only as a fragment quoted inside a systematic review ("Hernandez-Galvan et al. (2023) ... Subject-independent meta-learning ... 12 from KaraOne"), and it is not among the 10 classified priors. The condition is probably not identical to Sharon's. Few-shot prototypical testing normally takes a labeled support set from the held-out subject, and 12 of 14 subjects were used. Even so, it is the closest higher earlier value on the same corpus, prompts and subject-independent split. MultiDiffNet's own unseen-subject protocol also uses calibration trials from the test subject (Sec. 3.3), which makes the comparison closer.
   Fix: read the BSPC paper at the result passage. Add it to the M12 population, which makes the leave-one-subject-out count 5 of 11. Then either (a) restate the standing as "below the best: 35.82% without target-subject data [2], 91.5% with a few labeled shots from the held-out subject [new]", or (b) state in one sentence why the labeled-support condition excludes it from the comparison. The Verdict, `standing`, `short` and the M12 cell all have to change together.

2. **Major: the Appendix and Verdict say no concurrent or later work reports the condition, but a concurrent work reports a higher figure on it.**
   Text at fault: "no later work reports this condition (Appendix)" (Verdict) and "[concurrent] 4 besides the target, [later] 4; none reports 11-prompt accuracy on subjects absent from training" (Appendix).
   Evidence: TeleProNet (Zhang, Ding and Chen, "Towards Telepathic Communication: A Multi-Band EEG Model for Imaginary Speech Decoding," APSIPA ASC 2025, pp. 1645-1650, October 2025) is [concurrent]. It reports "93.84% accuracy on an 11-class task under a leave-one-subject-out setting" on KARA ONE. It used 8 of 14 subjects, and its test episodes draw 3 labeled support trials per class from the held-out subject (Sec. IV.C).
   Fix: add it as [concurrent] and name its condition: 8 subjects, 3 labeled shots per class from the test subject. The standing "today" then becomes "no result without target-subject labels; with three labeled shots, a concurrent system reports 93.84% [concurrent]". These values sit far from the near-chance figures in [3]. That contrast is itself a point for "What the field needs next" (leakage-controlled evaluation).

3. **Major: the run-spread argument targets the variant the paper does not headline.**
   Text at fault: "its 1.01-point lead over EEGNet is inside its own 1.29-point run spread" (Verdict) and "the protocol undoes the imagined-speech conclusion of Sec. 4.3 ... the lead is inside the run spread" (M12).
   Evidence: the Sec. 4.3 conclusion reads "MultiDiffNet improves cross-subject accuracy from 10.61% (EEGNet) to 12.12%". That is the Mixup variant, 12.12±0.38 against 10.61±0.93 (Table 1, three seeds per Appendix D.1). Its 1.51-point lead is larger than either seed SD and larger than their sum (1.31)<!--calc-->. The review's argument holds only for the plain 11.62±1.29 variant.
   Fix: give both. The plain model's 1.01-point lead is inside its seed SD. The Mixup lead of 1.51 points clears the seed spread, but it comes from 3 seeds on the same two held-out people. So the conclusion is undone by the two-subject test set, not by seed spread. Apply the same change to linkedin.txt ("its 1-point lead over EEGNet is within its own run-to-run spread").

4. **Major: the concurrent re-evaluation is overstated in the Verdict and `standing.today`.**
   Text at fault: "a 2026 re-evaluation [concurrent] finds KARA ONE decoding near chance [3]" (Verdict) and "finds within-category KARA ONE decoding at or near chance even within subjects" (`standing.today`, which is correct).
   Evidence: Van Dyck and Van Hulle, Table 2: within-category KARA ONE pairs are 48.8-55.7% balanced accuracy (correctly given in M12). The cross-category phone/word pair, however, reaches 93.2% (FB-CSP) and 91.4% (FgMDM), and the authors attribute part of this to duration differences. The 11-prompt task mixes 7 phones and 4 words, so it contains exactly those cross-category distinctions.
   Fix: in the Verdict write "finds within-category KARA ONE pairs near chance [3]". Optionally add that cross-category pairs separate well, partly on duration.

5. **Minor: the seen–unseen gap claim also fails on imagined speech, the review's own headline task.**
   Text at fault: "'Consistently reduces the seen–unseen accuracy gap across all tasks' (Sec. 4.3) fails on P300: 5.88 points against EEGNet's 1.55 (Table 1)".
   Evidence: on imagined speech in Table 1 the gap is MultiDiffNet 15.55-11.62 = 3.93 points, and 17.57-12.12 = 5.45 with Mixup, against EEGNet 11.26-10.61 = 0.65<!--calc-->.
   Fix: "fails on P300 (5.88 vs 1.55 points) and on imagined speech (3.93, or 5.45 with Mixup, vs 0.65) (Table 1)" with `<!--calc-->`.

6. **Minor: the normalization finding is stated as fact about the paper but rests on the released code.**
   Text at fault: "Unseen-subject normalization (M03) uses statistics of scored trials, unreported" (Verdict); linkedin.txt "Normalization for unseen subjects uses statistics from the same trials that are then scored. This is unreported."
   Evidence: Sec. 3.3 does report calibration trials ("statistics are estimated on-the-fly using their own calibration trials"). It omits their number and whether they are scored. The scored-trial overlap comes from the current repository (main.py:163-171, notes t79/t81/t95), and the review's M03 section words it correctly.
   Fix: in the Verdict write "in the released code, unseen-subject normalization (M03) uses statistics of trials that are then scored; the paper gives no count". In linkedin.txt write "In the released code, ... The paper does not say how many trials, or that they are scored."

7. **Minor: the corpus paper's own subject-independent test is left out of the M12 design count.**
   Text at fault: "Prior 11 (10 classified, 1 without source text: the corpus paper ...)" and "4 of 10 earlier KARA ONE decoders test every subject as unseen".
   Evidence: the KARA ONE release (Zhao and Rudzicz 2015) describes "a subject-independent approach with leave-one-out cross-validation" in which each subject is tested with models trained on all others (dataset page; binary phonological tasks). The lessons require counting a known study that has no source text instead of leaving it unclassified.
   Fix: classify it as leave-one-subject-out, which gives 5 of 11, or 6 of 12 with finding 1. Do this in the Verdict, M12 section, slots.json (`n`, `matched`) and Appendix.

8. **Minor: the seen-subject comparators lack the conditions that decide them.**
   Text at fault: "Seen-subject accuracy (17.57% with Mixup) also trails earlier figures of 53.36% [8] and 57.15% [10] under easier splits."
   Evidence: Saha 2019's 53.36% is the "Phonological features" column of Table 5 on a 10% mixed-subject test (EEG-only input 28.08%). Panachakel 2019's 57.15% covers 8 of the 14 subjects, with per-channel majority voting under within-subject cross-validation (Table I).
   Fix: "53.36% with an intermediate phonological-feature stage on a 10% mixed-subject test (28.08% from EEG features alone) [8] and 57.15% on 8 subjects with within-subject cross-validation [10]".

9. **Minor: the Table 1 vs Appendix Table 2 inconsistency is stated for P300 only.**
   Text at fault: "Appendix Table 2 gives MultiDiffNet 76.26% unseen P300 accuracy, Table 1 79.47%, while EEGNet matches (87.24%)."
   Evidence: motor imagery also differs. EEGNet is 46.18 in Table 1 and 43.89 in Table 2. MultiDiffNet is 39.24 in Table 1 and 40.25 in Table 2. The EEGNet lead the review cites (46.18 vs 39.24) therefore shrinks from 6.94 to 3.64 points<!--calc-->. The Questions section already asks about both tasks.
   Fix: add one clause on motor imagery to that bullet, with `<!--calc-->`.

10. **Minor: a later cross-subject KARA ONE evaluation is missing from "today".**
    Text at fault: "no later work reports this condition (Appendix)" and `standing.today`.
    Evidence: Adeika and Osuagwu, "Cross-subject decoding of imagined speech from scalp EEG: a leakage-controlled evaluation on three public corpora," arXiv:2610.20954 (October 2026, [later]). The corpus set includes KARA ONE. It trains on one participant and tests on another and reports mean pair-transfer accuracy within 0.006 of chance on every corpus. This is not leave-one-subject-out on 11 prompts, but it is the strongest later evidence on subject transfer for this corpus.
    Fix: cite it as [later] in the M12 section, worded as subject-to-subject transfer, not leave-one-subject-out.

11. **Minor (format): stray dash in the State of the art lines.**
    Text at fault: "**State of the art:** – No earlier diffusion decoder reports unseen subjects" (M06) and "**State of the art:** – Diff-E (2023) tests held-out trials" (M03).
    Evidence: the "–" is the table convention for an empty cell. In prose it reads as a typo.
    Fix: remove the leading "– ".

linkedin.txt against the review: the post matches the review except in three places. Finding 3: the "within its own run-to-run spread" sentence does not hold for the headline Mixup result. Finding 6: "This is unreported" overstates, because the paper reports calibration trials but not their count or overlap. Findings 1 and 2: "An earlier study ... reported 35.82%" should not imply this is the only or best earlier cross-subject figure once the prototypical-network results are handled.

Count: 11 findings (4 major, 7 minor).

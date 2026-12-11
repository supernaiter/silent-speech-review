Evaluator: a language model separate from the writer

Evaluation of the DMF2Mel review (arXiv 2507.07526; wiki source arxiv-2507.07526/source/text.txt, v3, checked as the target article; numbers identical to v1 per the review). Comparators checked: SSM2Mel (arxiv-2501.10402 text), ConvConcatNet (arXiv 2401.04965v1, fetched), cross-attention WaveNet (isca-li24ga_interspeech text), HappyQuokka (arXiv 2305.06806v1, fetched), HFFN-ID (ijcai-2026-402-hffnid text), the released DMF2Mel train.py (jsDelivr mirror of github.com/fchest/DMF2Mel@main, DMF2Mel/train.py, 236 lines), and the published SSM2Mel review (origin/main, verdict.json).

## Findings

1. **Major. Sec. 6.1 vs Table 1 "mismatch" is a misreading.**
   Text at fault: "Sec. 6.1 gives held-out-subject scores of 0.0125, 0.01 and 0.007 for VLAAI, HappyQuokka and SSM2Mel, against 0.0355, 0.038 and 0.041 in Table 1." Also in the Verdict ("the text and Table 1 disagree on the baselines"), the M12 slot note ("prose and Table 1 disagree"), and the first question for the authors.
   Evidence: 0.048 − 0.0355 = 0.0125, 0.048 − 0.038 = 0.010 and 0.048 − 0.041 = 0.007 <!--calc-->. These are DMF2Mel's margins over each baseline, the same form as the held-out-story sentence just before ("increases in the Pearson correlation coefficient of 0.024, 0.016, and 0.008", which also equal 0.074 minus each Table 1 value). Sec. 6.1 mislabels the margins as "respective scores". The numbers agree with Table 1.
   Fix: delete this as a problem in the Verdict, the M12 section, the slot note and the questions. At most add a minor line: "Sec. 6.1 calls DMF2Mel's held-out-subject margins (0.0125, 0.01, 0.007) the baselines' 'scores'." The M12 section then rests on two problems, not three, and should say so.

2. **Major. The standing omits closer prior yardsticks, and its 0.0420 anchor misleads.**
   Text at fault: standing.prior_best "ConvConcatNet, first in the 2024 challenge at 0.0420 on 20 unseen subjects…" and the Verdict's opening sentence.
   Evidence: "No shared measure" is correct for 0.0420. That figure comes from a 520-model ensemble on the hidden 2024 test set: 20 other subjects, stimuli unseen except AB1 (ConvConcatNet Sec. 2.1, 2.3). DMF2Mel trains on 70 SparrKULee subjects and tests 15 other SparrKULee subjects on stimuli from training (Sec. 5.1). So 0.0420 is not a matched yardstick, and printing it next to 0.048 suggests DMF2Mel beats the challenge winner. Two prior results sit closer to DMF2Mel's held-out-subject condition, and the review leaves both out:
   - ConvConcatNet's own 4-fold subject-wise validation on SparrKULee, with unseen subjects and unseen stimuli: 0.058 for one model and 0.063 for the ensemble (fold means of Tab. 2 <!--calc-->).
   - Cross-attention WaveNet, which held out participants 27–42 and scored 0.0651 (Sec. 3.1, Table 1). Its checkpoint was chosen on that set.
   Both exceed DMF2Mel's 0.048, on a condition that is at least as hard (unseen subjects). Splits, subject sets and model selection still differ, so the standing stays "no shared measure". But the prior_best text should give these figures with their conditions, as the published SSM2Mel review does (it cites 0.063 as "the mean of ConvConcatNet's four 130-model fold ensembles on unseen subjects and stimuli").
   Fix: rewrite prior_best and the Verdict sentence. Suggested: "ConvConcatNet reports 0.058 for one model (0.063 ensembled) in subject-wise cross-validation on SparrKULee with unseen subjects and stimuli, and 0.0420 on the challenge's hidden 20-subject test; cross-attention WaveNet 0.0651 on 16 held-out SparrKULee subjects with checkpoint selection on that set. None is on DMF2Mel's split, and DMF2Mel compares with neither."

3. **Major. The "today" line and the M06/M12 state-of-the-art cells treat HFFN-ID's Table 1 as a same-split comparison.**
   Text at fault: "today HFFN-ID [later] lists DMF2Mel at 0.063 on an 80/10/10 split, below SSM2Mel's 0.069 and its own 0.072"; "HFFN-ID's later table reverses the order of the two group models"; the M06/M12 state-of-the-art cells "HFFN-ID 0.0723 on an 80/10/10 split, listing DMF2Mel at 0.063".
   Evidence: HFFN-ID Table 1 repeats SSM2Mel's Table I exactly: VLAAI 0.050, HappyQuokka 0.052, ConvConcatNet 0.058, ConvConcatNet ensembled 0.063, SSM2Mel 0.069. The ConvConcatNet rows are ConvConcatNet's own cross-validation fold means, not results on an 80/10/10 split. HFFN-ID does not say where DMF2Mel's 0.063 comes from. Its 0.063 matches neither of DMF2Mel's reported values, nor DMF2Mel's composite score of 0.0653. The table therefore mixes copied numbers from several protocols, and the "reversed order" carries no protocol evidence. HFFN-ID also reports no result on subjects absent from training. Under the format rule, a state-of-the-art cell needs the same task and condition. The review itself says HFFN-ID "does not report DMF2Mel's split".
   Fix: set the M06 and M12 state-of-the-art cells (table and slots.json) to "–". Reword "today" along these lines: "HFFN-ID [later] reports 0.0723 on its own 80/10/10 split. Its comparison table repeats SSM2Mel's baseline values and lists DMF2Mel at 0.063 with no stated source, so it does not rank the two." Drop "reverses the order" from M06, and drop the third "field needs next" item, or reword it as a request for one shared protocol without saying the orderings conflict.

4. **Major. The "within module-count swing" argument does not support "the state-of-the-art claim … does not hold".**
   Text at fault: "the 0.008 lead over SSM2Mel is no larger than the swing between adjacent module counts (Table 3)"; "Moving DC-FAM from 4 to 6 modules drops the score from 0.074 to 0.060 … swings larger than that lead."
   Evidence: Table 3 compares different architectures, so it shows sensitivity to configuration, not run-to-run spread. Several adjacent steps in Table 3 are also smaller than 0.008: convMamba 1→2 is 0.004, DC-FAM 1→2 is 0.001, HAMS 4→6 is 0.003 <!--calc-->. The review also omits that the authors report a per-subject test against SSM2Mel (median 0.077 vs 0.064, p < 0.01, Sec. 6.1, Fig. 3). The valid grounds are these: no seeds or repeated runs, ConvConcatNet and cross-attention WaveNet not compared, and test-set monitoring in the released script.
   Fix: change "does not hold" to "is not established". Replace the Table 3 argument with "no repeated runs or seeds are reported (Sec. 5.2)". Credit the authors' per-subject test and add its caveat: the test is on held-out stories only, and Fig. 3 is captioned "subjects 1–85" although that split has 70 subjects (see finding 6).

5. **Major (missed). The "rerun" baselines coincide with numbers from other protocols.**
   Text at fault: "its leads are over reruns of VLAAI (0.05, 0.0355), HappyQuokka (0.052, 0.038)…" and "reruns its baselines (Table 1 caption)".
   Evidence: DMF2Mel's held-out-story values for VLAAI (0.05) and HappyQuokka (0.052) equal the values in SSM2Mel's Table I, which used an 80/10/10 split. VLAAI 0.050 also equals the VLAAI mean of ConvConcatNet's cross-validation (0.0505 <!--calc-->) on unseen subjects and stimuli. DMF2Mel's envelope values for HappyQuokka (0.185) and SSM2Mel (0.208) equal SSM2Mel's Table II. Only the SSM2Mel mel value differs (0.066 vs 0.069). Matching values across different stated splits suggest that some "re-implemented" rows were carried over. This is an inference, not a demonstrated fact.
   Fix: in M12, add: "Its VLAAI and HappyQuokka mel values (0.05, 0.052) and its HappyQuokka and SSM2Mel envelope values (0.185, 0.208) are identical to SSM2Mel's tables, which used an 80/10/10 split, so it is unclear which rows were rerun on the 70/15 split." Add a matching question for the authors.

6. **Minor (missed). Figure 3/4 subject range conflicts with the split.**
   Text at fault: none (omission).
   Evidence: the captions read "held-out stories dataset across subjects 1–85", but held-out stories contain only the 70 training subjects (Sec. 5.1). The text cites "Figure 2" for the mel violin plot, which is captioned Figure 3.
   Fix: add one line under "Where the claims outrun the evidence".

7. **Minor. Code claim: verified, wording slightly off.**
   Text at fault: "the released training script evaluates the test sets every 10 epochs and saves every checkpoint with no best-validation rule (train.py)".
   Evidence: train.py lines 38–39 set writing and saving intervals of 10. Lines 179–225 compute validation and then test Pearson at each interval, and lines 227–229 save `model_epoch{N}.pt` every 10 epochs. There is no best-validation selection. The script has one test folder, not "test sets", and it saves every 10th epoch, not every epoch. The 2000-epoch, 10-second and "1:1:1" defaults are confirmed (lines 21, 23, 53).
   Fix: "the released training script scores its test folder alongside validation every 10 epochs and saves a checkpoint every 10 epochs, with no rule for choosing one on validation data".

8. **Minor. Convolution-with-attention count is low.**
   Text at fault: "convolution with attention was in 2 of 13 earlier decoders"; Appendix "convolution combined with attention 2 (ADT, cross-attention WaveNet)".
   Evidence: each ConvConcatNet block ends in "a sample spatial attention layer" (Sec. 2.2). HappyQuokka has a pre-conv layer and FFT blocks that use "the Transformer's self-attention mechanism and 1D convolutions" (Sec. 2.2). Both are prior, and the count is at least 4 of 13. The verdict ("standard") is unchanged and gains counterexamples.
   Fix: recount as at least 4 of 13 (ADT, cross-attention WaveNet, ConvConcatNet, HappyQuokka), updating the Verdict, the M06 usual-approach line and the Appendix.

9. **Minor. M03 attributes subject-ID conditioning to SSM2Mel and ignores HappyQuokka; this is inconsistent with the published SSM2Mel review.**
   Text at fault: "the subject embedding (M03) … is SSM2Mel's ESM"; M03 usual approach "One model without identity input".
   Evidence: HappyQuokka (2023) feeds "a one-hot encoding of a subject's identity" into a subject embedding (Sec. 2.3). The published SSM2Mel review states "Subject-ID conditioning (M03) is standard, after HappyQuokka".
   Fix: "one-hot subject ID conditioning, as in HappyQuokka [8] and SSM2Mel's ESM [3]".

10. **Minor. SSM2Mel's prior/concurrent label is borderline.**
    Text at fault: "SSM2Mel [concurrent]"; Appendix "selective state-space layer 0 (SSM2Mel is [concurrent])".
    Evidence: SSM2Mel v1 is dated 3 Jan 2025 and DMF2Mel v1 10 Jul 2025, a gap of 6 months 7 days. That is outside a strict ±6-month window, and inside only under the Appendix's month-granularity rule. The published SSM2Mel review uses the same symmetric label, so the two reviews are consistent. The body also says "published by the same group six months before".
    Fix: keep the label, since the month rule is stated, but in M06 call SSM2Mel "the group's own earlier model (first public 3 Jan 2025)" so that the convMamba credit is plainly not new.

11. **Minor. Body length exceeds the limit.**
    Text at fault: the body from "## Verdict" to the Appendix.
    Evidence: 7,143 characters <!--calc-->, above the 7,000 maximum.
    Fix: the deletions in findings 1, 3 and 4 bring it under the limit.

12. **Minor. Slot note conflicts with the body.**
    Text at fault: M03 note "Removing ESM costs 0.005 on held-out stories", while the body says Tables 2–4 "do not state which split they report".
    Fix: "Removing ESM costs 0.005 (Table 2, split unstated)".

Checked and correct: 0.074/0.048 and every Table 1 value; 48% and 35% are over VLAAI <!--calc-->; InfoNCE +0.004 (Table 4); ablation values (Table 2); "imagined speech" in the Abstract and the listening task (Sec. 5.1); ConvConcatNet 0.0420 / 20 test subjects and cross-attention WaveNet 0.0413 (second place); the 7-of-13 held-out-subject count is plausible and consistent with the SSM2Mel review's 6 of 12 one window earlier. DOIs for DMF2Mel, ConvConcatNet, SSM2Mel, VLAAI, ADT, cross-attention WaveNet (both versions), HappyQuokka and HFFN-ID resolve to the stated titles and venues. Apart from findings 1, 3 and 9, the review agrees with the published SSM2Mel review (SSM2Mel rerun at 0.066/0.041, Mamba credited to SSM2Mel, "imagined speech" mislabel).

Count: 12 findings, 5 major (1, 2, 3, 4, 5) and 7 minor.

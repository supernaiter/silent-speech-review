Evaluator: a language model separate from the writer

# Evaluation: Using Lip Reading Recognition to Predict Daily Mandarin Conversation (ieee-9777678-dmclr)

Sources checked: the target text (wiki papers/ieee-9777678-dmclr/source/text.txt, IEEE Access 10, 53481-53489, first public 2022-05-18), the SyncVSR text (arxiv-2406.12233, Table 1), the SwinLip text (arxiv-2505.04394, Tables 9-10), the Feng et al. text (arxiv-2011.07557), the two audit files, slots.json, verdict.json, and Crossref records for the DOIs.

Points checked and found correct: the Abstract says 86.6% on LRW while Sec. V.B.2 says 88.6% ("88.6% (↑0.0%), and 57.2% (↓0.6%) accuracy in comparison to [30]"), and the review reports this properly as an internal inconsistency. The leave-one-subject-out figure of 69.5% is correct (Sec. V.C: "average accuracy of 69.5%", variance 67.41, standard deviation 8.21, against 7.16 and 2.7 in the original setup). These quotes match the source: "we attempt to rebuild these codes", "quite steep drop in accuracy compared with prior methods", "data from target subjects or patients during deployment", "competitive performance" (Sec. VI), "practical in real life", and "no suitable public dataset with sentence-level classes". These figures match the source: 76.1 / 94.2 / ↑18.1, 78.9 / 44.6, 50% / 70% (Fig. 5), and the 7:2:1 random division. CMLR is cited in Sec. II.C. Every calculation marked <!--calc--> is correct (0.2, 1.5, 3.6, 9.2, 24.7). The Crossref titles, pages and venues match for the target, CE-TSM (LNCS, 474-482), SyncVSR (Interspeech 2024, 867-871), CMLR (ACM MM Asia 2019) and LRW-1000 (FG 2019). The body runs about 6,900 characters from Verdict to Appendix, inside the 2,500-7,000 range. No pipeline vocabulary appears before the Appendix.

## Findings

1. **Major: the standing label "first of its kind" is the wrong category.** Text at fault (verdict.json `standing.at_publication`): "first of its kind". The task field also names "shared measures: LRW and LRW-1000 word accuracy", and the basis says "on the two shared benchmarks the model is level with the best earlier figure on LRW and 0.6 points below it on LRW-1000."
   - Evidence: the 94.2% comes from a private dataset the authors recorded themselves. A new dataset with no comparator is not a first demonstration of a capability. Closed-set phrase lip reading from frontal video existed well before 2022, including OuluVS phrases, MIRACL-VC1 phrases and the review's own M12 population (Lu and Li 2019, digits). The review gives no evidence that 100-class Mandarin phrase classification was first.
   - The label also clashes with the slots. Under SKILL.md step 4, a first-of-its-kind standing implies an `ahead` component (rule c), yet all slots are `standard`.
   - The paper itself puts a shared measure forward: LRW and LRW-1000 in Table 6 and the Abstract. The standing should be judged on that measure.
   - Fix: set `at_publication` to "level with the best". Set `task` to "LRW word accuracy (LRW-1000 also reported)". Keep `paper` at 88.6% (86.6% in the Abstract) / 57.2%. Add a note that DMCLR has no comparator. Reword the first Verdict sentence to lead with the shared-benchmark standing, and keep "no earlier counterpart" for DMCLR as a subordinate clause.

2. **Major: the "today" state of the art is wrong for LRW-1000, and its conditions are missing.** Text at fault: "today SyncVSR [later] reaches 93.2% and 58.2%" (Verdict), "Today SyncVSR (2024): 93.2% on LRW without word boundaries and 58.2% on LRW-1000" (M06), `standing.today`, the M06 table cell, and ref 3 "State of the art for visual-only LRW and LRW-1000".
   - LRW-1000 evidence: SwinLip (Park, Park and Park, arXiv 2505.04394, 2025), Table 10, reports "SwinLip + Bi-GRU + WB (Ours) 59.41" with no audio data. The text adds: "achieved the word accuracy of 59.41%, surpassing all previous works". That is above SyncVSR's 58.2%, and SyncVSR's training uses audio tokens.
   - LRW evidence: SyncVSR's 93.2% (no word boundaries) and 95.0% (with word boundaries) both use audio-derived targets in training (SwinLip Table 9 marks them "∗ audio data was used").
   - The target uses no audio in training, and it does not state its word-boundary use. A like-for-like "today" line therefore needs both conditions.
   - Fix: give LRW today as SyncVSR 93.2% without / 95.0% with word boundaries, with audio-token targets in training [later]. Give LRW-1000 today as SwinLip 59.41% with word boundaries, video only, 2025 [later]. Add SwinLip as a reference (arXiv:2505.04394). Change ref 3's role text to "State of the art for LRW".

3. **Major: "the added 1D convolutions bring no gain on either shared benchmark" is not supported, and the review's own numbers contradict it.** Text at fault (Verdict and M06): "the added 1D convolutions bring no gain on either shared benchmark" and "On the shared benchmarks the change brings no gain".
   - Evidence: the paper has no ablation of the 1D convolutions. Its only ablation is on temporal and spatial resolution (Sec. V.C).
   - Matching CE-TSM, which is a different front end (TSM), says nothing about the effect of the 1D convolutions.
   - The proper control is the shared recipe of Feng et al. (SE-ResNet-18 + Bi-GRU). The review itself computes that the target leads it by 0.2 points (LRW) and 1.5 points (LRW-1000) with word boundaries, and by 3.6 and 9.2 points without. No run spread is reported.
   - Fix: write "the paper shows no isolated effect of the 1D convolutions: there is no ablation, and the only same-recipe comparison (Feng et al.) gives a 0.2 / 1.5-point lead with word boundaries, within unreported run spread, or 3.6 / 9.2 without, depending on an unstated condition."

4. **Major: the M06 usual-approach count is a mention count presented as a design count.** Text at fault: table cell "Recurrent back end (40)" and Verdict "40 of 42 earlier LRW or LRW-1000 decoders name a recurrent back end". slots.json M06 has matched_tier "pattern match".
   - Evidence: the audit note states that these are main-text keyword mentions and upper bounds. A study is counted if it mentions LSTM or GRU anywhere, and 30 of the same 42 also mention temporal convolution.
   - Among the strongest 2020-2021 LRW systems, most use an MS-TCN or DC-TCN back end (SyncVSR Table 1: Born-Again, Ma et al. DC-TCN, MVM, WPCL+APFF, Training Strategy, MTLAM). For a 2022 target, "recurrent back end" as the default design is therefore doubtful.
   - The writer brief requires table counts to be design counts.
   - Fix: classify the 42 by the back end each one actually uses. Otherwise set `matched` to null and describe the usual approach in words without a count (for example, "recurrent (BiGRU/LSTM) or temporal-convolution back end after a ResNet-18 front end"). In the M06 text, note that adding 1D convolutions moves toward the temporal-convolution practice rather than away from the field.

5. **Minor: stronger [concurrent] LRW and LRW-1000 results are not mentioned, and the CE-TSM figures are unverified.** Text at fault: "level with the best earlier figure it lists on LRW (88.6% against 88.6% for CE-TSM)".
   - Evidence: CE-TSM's 88.6 / 57.8 is taken only from the target. Neither SyncVSR Table 1 nor SwinLip Tables 9-10 list CE-TSM, and a web check did not confirm its numbers.
   - The best prior-labelled figures found elsewhere are below or near 88.6: Ma et al. distilled 88.5 (2020), MVM 88.5, Feng 88.4 with word boundaries. For LRW-1000 they are below 57.8: Feng 55.7. So "level with the best prior" holds, provided the CE-TSM figures are correct.
   - Within ±6 months, stronger results exist: Koumparoulis and Potamianos, ICASSP 2022, LRW 89.52; Ma et al., "Training strategies for improved lip-reading", ICASSP 2022, 90.4 without / 92.1 with word boundaries; Wang et al. 3DCvT, IEEE Access 2022, LRW-1000 57.5 with word boundaries.
   - Fix: add one clause naming Koumparoulis and Potamianos (89.5%) and Ma et al. (90.4%) as [concurrent] stronger LRW results. Keep "as the paper lists it" for CE-TSM.

6. **Minor: the M12 `standard` verdict needs an explicit reason for not being `ahead`.** Text at fault: "Evaluation (M12) is standard: unlike the three earlier classifiers of self-recorded word sets (Appendix), it names a test portion and tests unseen speakers".
   - Evidence: by the review's own account, the target has two design features that none of the three priors has: a named held-out test portion, and a leave-one-subject-out test. Rule 7 allows `ahead` by design.
   - `standard` is still the better call: the headline 94.2% uses the random division, and Sec. III.A ("1000 unique videos"), read with Sec. III.C (10,000 samples after augmentation, divided "randomly"), makes it very likely that augmented copies of one recording fall on both sides of the split.
   - The review gives the "behind" rule but never says why the result is not `ahead`.
   - Fix: add one clause: "not ahead, because the stricter test is a side experiment and the reported result uses a division likely to put augmented copies of one recording on both sides."
   - Related: the source supports the leakage inference more strongly than "If they are augmented copies" suggests, because Sec. III.A states 1,000 unique videos (one per phrase per speaker). The wording can be firmer while staying an inference.

7. **Minor: the M12 table cell misdescribes Lu and Li.** Text at fault: "No separate test set, or none stated (3)".
   - Evidence: Lu and Li divide randomly 80/20 into training and test. They do have a test set, just no separate tuning set.
   - Fix: "Test set not kept apart from tuning, or division not stated (3 of 3)".

8. **Minor: the M12 population of 3 looks thin.** Text at fault (Appendix): "first public before 2021-11 ... 3 studies".
   - Evidence: camera-based classifiers of self-recorded command or phrase sets before 2021 include Lip-Interact (Sun et al., UIST 2018: phone front camera, 44 commands, deep network), and it does not appear among the candidates.
   - Fix: check Lip-Interact and similar HCI command classifiers, and either include them or record each exclusion and its reason in the Appendix.

9. **Minor: "against the authors' own re-implementations" overgeneralizes.** Text at fault: "is measured against the authors' own re-implementations ('we attempt to rebuild these codes', Sec. V.B.1)".
   - Evidence: the full sentence is "considering some of the codes are not open-sourced, we attempt to rebuild these codes and confirm the accuracy of our re-implementation is close to the original paper." Only some baselines were rebuilt.
   - Fix: "measured against baselines the authors ran themselves, some of them re-implemented from the papers".

10. **Minor: the 24.7-point gap compares different aggregates.** Text at fault: "69.5% on average ... 24.7 points below the headline<!--calc-->".
    - Evidence: 69.5% is the mean over held-out subjects (Table 8, Setup II). 94.2% is pooled test accuracy on the random division. The like-for-like comparator is the Setup I per-subject mean in Table 8.
    - Fix: compare with the Table 8 Setup I mean if it is available. Otherwise keep the comparison and state that one figure is a per-subject mean and the other is pooled accuracy.

11. **Minor: `short` drops the LRW-1000 result and says "inflate" without support.** Text at fault: "it only equals the best earlier LRW figure; seen speakers and a random split inflate it".
    - Evidence: the result is below the prior on LRW-1000. Whether the random split inflates the result rests on the 69.5% unseen-speaker figure, which is fine, but "inflate" is stated as established.
    - Fix (under 200 characters): "Level with the best earlier LRW result and below it on LRW-1000; its 94.2% on its own 100-sentence Mandarin set uses seen speakers (69.5% on unseen ones)."

Count: 11 findings (4 major, 7 minor).

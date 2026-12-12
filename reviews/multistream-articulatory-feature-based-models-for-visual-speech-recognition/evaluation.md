Evaluator: a language model separate from the writer

# Evaluation: Multistream Articulatory Feature-Based Models for Visual Speech Recognition (rs-19574628-saenko)

Source check: the wiki source is the final published TPAMI version (MIT open-access copy, "Version: Final published version"; received 31 Mar 2008, published online 23 Dec 2008). Table 1-3 values in the review were checked against the PDF table images, and all match: Table 2 232.8/216.3, 232.7/200.1, 232.6/225.8, 135.8/125.6, oracle 113.0/109.7; Table 3 31, 34, 43 | 69, 52, 58, 64, 66, 78, 79. The Sec. 5.2.2 numbers are right too: 123.3/121.5/119.0/118.5; 64.6 to 52.1, p 0.02; 210.5 to 218.4. The arithmetic checks out (41.6%, 3.5%, 19.3%; 40 test recordings per fold, so one recording is 2.5 points). The Dupont and Gan quotes are present in the wiki sources. All DOIs resolve to the stated titles (TPAMI.2008.303, ICASSP.2005.1416343, ICCV.2005.251, 10.1145/1027933.1027960, ICSLP.1998-276), and arXiv 2406.12233 is SyncVSR. There is no linkedin.txt in the work dir or in the aux dir.

Comparator sources obtained for this evaluation (both open author copies):
- Saenko et al., ICASSP 2005 (target ref. 35): https://sls.csail.mit.edu/archives/root/publications/2005/saenko_livescu_icassp_05.pdf (sha256 66515555105eeada6c1e90d90c381f2cde84691177e554656bdfd528e13be88e).
- Saenko et al., ICCV 2005 (target ref. 36): https://home.ttic.edu/~klivescu/papers/saenko_iccv_05.pdf (sha256 b701b4caf9ae128363ceafbbf298c23c53a6e43b9d29c67d61dadc2bdbccec13).

## Findings

1. **major — Standing: "no shared measure" is wrong, because the authors' 2005 papers report numbers on the same tasks, data and split.**
   Text at fault: Verdict sentence 1, "...on in-house tasks whose only earlier numbers are the authors' own 2005 versions, not restated (Table 2, footnote 4) [2]: no shared measure then or today". Also verdict.json `standing.at_publication: "no shared measure"` and `prior_best: null`.
   Evidence, word task: ICASSP 2005 Sec. 4.1 uses "21 utterances taken from a single speaker in the AVTIMIT", with a vocabulary of 1793 words, "10 utterances were used for training and 11 for testing", and a "70-word test set". This is the same split as TPAMI Sec. 5.1.1 (10/11). ICASSP 2005 Table 2 gives viseme 281.6 (async 262.7), feature forced-train 216.9 / 209.6, feature manual-train 165.4 / 149.4, and oracle 113.0 / 109.7. The oracle rows are identical to TPAMI Table 2, which confirms the same test set.
   Evidence, phrase task: ICCV 2005 Table 6 uses the same 20 stereo commands, two speakers and three repetitions, with train-on-two/test-on-one folds ("out of 40"). Whole-word results are viseme+GM 51.6%, feature+GM 64.1% and async feature+GM 65.8%; dictionary results are 30.8 / 34.2 / 43.3.
   So a matched prior exists on both tasks, and it is the authors' own. The 2009 paper improves the word task from 149.4 to 125.6 (async, manual labels) and the phrase task from 65.8% to 79%.
   Fix: rewrite standing as "ahead of the authors' own 2005 figures on the same in-house data and split (mean correct-word rank 125.6 vs 149.4, one speaker, 70 test words; 79% vs 65.8% on 20 phrases, two speakers); no independent result on either task then or later". Fill `prior_best` with the two 2005 figures and cite [2] and [4] for them. Keep LRW out of the standing except as context.

2. **major — The deciding priors were not read; the description of what is new is wrong; Table 3 partly restates ICCV 2005.**
   Text at fault: "New here are a whole-word feature model, a teeth feature and the observation-model comparison." The Appendix and verification_status also say the 2004/2005 papers are "labelled from the target's Secs. 1 and 6" / "labelled from the target's own description".
   Evidence: ICCV 2005 already has the whole-word AF model with Gaussians over SVM scores (feature+GM, sync and async). It also already compares soft evidence with Gaussian observation models, and dictionary-based with whole-word models (Table 6, Sec. 4.4). The TPAMI Table 3 columns 6V-dict 31, 3AF+VE 34, 3AF-dict 43, 6V 52, 3AF 64 and async+3AF 66 are the ICCV numbers rounded (30.8, 34.2, 43.3, 51.6, 64.1, 65.8). The new elements are:
   - the teeth feature (4-AF: 78 / 79);
   - the 8-viseme and PCA baselines;
   - the multi-speaker word experiment (Sec. 5.2);
   - retrained classifiers on the word task.
   Both papers are freely available, so the rule against resting a verdict on unread papers applies.
   Fix: name the new elements as listed above. State that the three-feature phrase results repeat ICCV 2005. Cite the 2005 papers from their own text with locations. Drop the "labelled from the target's description" wording.

3. **major — The claims section mischaracterizes Table 2.**
   Text at fault: "Table 2 contradicts 'using feature classifiers always improves the word ranks' (Sec. 5.1.2): the canonic synchronous rows give 232.7 against 232.8."
   Evidence: lower rank is better, so 232.7 against 232.8 is a (negligible) improvement. Every Table 2 feature/viseme pair improves (232.8 to 232.7, 216.3 to 200.1, 232.6 to 135.8, 225.8 to 125.6). The sentence is literally true for Table 2.
   Fix: "'Always improves' (Sec. 5.1.2) rests in the canonic synchronous row on a 0.1-rank difference with p 0.5, and Sec. 5.2.2 shows feature classifiers worse on the three poor speakers (210.5 to 218.4)." The Verdict's "ties" is fine.

4. **major — The Verdict overreaches with "not established for the word task".**
   Text at fault: "...so the claim of better results 'on both tasks' (Sec. 6) is not established for the word task."
   Evidence: on the word task the feature model is significantly better with manual labels (135.8 vs 232.6, p 4e-05; 125.6, p 5e-05; Table 2), and on the five better-tracked speakers (p 0.02; Sec. 5.2.2). What is not shown is a gain with automatic labels across all speakers.
   Fix: "...so the claim of better results 'on both tasks' (Sec. 6) holds on the word task only with hand labels for one speaker or for the five speakers kept by classifier accuracy."

5. **minor — The M06 "standard" call is defensible, but its stated reason has to change once finding 1 is applied.**
   Text at fault: "Verdict: standard; the lineage is the authors' own, and the large gains need hand labels or a selected speaker subset."
   Evidence: 63 of 69 earlier decoders use no feature intermediate. Five of the six that do are the same group's, and Gan et al. 2007 (AVSP, Aug 2007, prior) is the independent one. So the design was not new: the ICASSP/ICCV 2005 papers are the first demonstration.
   The gain over the matched 2005 prior comes from two sources, and neither is repeated or tested:
   - The teeth feature: 64 to 78, about 17 of 120 phrase recordings, two speakers, three folds, no significance test (the ICCV paper did report McNemar tests).
   - Retrained classifiers: 149.4 to 125.6 on one speaker and 70 words.
   This does not meet the "ahead" bar of repetition plus a deciding prior. Standard is the honest call, with ahead rejected explicitly.
   Fix: state that the paper beats its own 2005 numbers on the same data, but only through a new teeth feature and retrained classifiers, with no test and one or two speakers. That is why the verdict is standard rather than ahead under the rule that a best-of-its-time paper normally earns one ahead.

6. **minor — The retrained classifiers erased the automatic-label advantage that ICASSP 2005 reported.**
   Text at fault: none; this is a missed point that strengthens the review's hand-label argument.
   Evidence: in ICASSP 2005 Table 2 the forced-label feature model beats visemes (216.9 vs 281.6, p .03). In TPAMI Table 2 the viseme baseline improves to 232.8 while the canonic feature model gets worse (232.7, p 0.5). Footnote 4 says only that "mean ranks are better than in earlier work [35] due to improvements to the classifiers".
   Fix: add one sentence to the claims section saying this. It shows the automatic-label gain did not survive better classifiers.

7. **minor — A per-fold counterexample exists, and the per-fold question is answerable.**
   Text at fault: Question "What are the per-fold accuracies on the phrase task...?"
   Evidence: ICCV 2005 Table 6 gives the per-fold numbers for the three-feature models. On the med-fast/slow fold the viseme baseline (27/40) beats feature+GM (25) and async (24). The authors there say "the baseline does better than the AF models".
   Fix: replace the question with this finding for the 3-AF models. Ask only for the per-fold and significance results of the 4-AF models.

8. **minor — The 30% vs 31% inconsistency is rounding.**
   Text at fault: the bullet "The text gives the viseme dictionary baseline as 30% (Sec. 5.3.3); Table 3 shows 31." and the matching question.
   Evidence: ICCV 2005 Table 6 gives 30.8%.
   Fix: delete both.

9. **minor — The word-token question is answered by the 2005 paper.**
   Text at fault: "How many word tokens are scored for speaker 03 (Table 2)...?"
   Evidence: ICASSP 2005 Sec. 4.1 gives a "70-word test set" from the same 11 utterances.
   Fix: state 70 test words in the standing and the M06 section, and keep the question only for the eight-speaker set.

10. **minor — The speaker selection is incomplete as stated, and the authors' own caveats are not credited.**
    Text at fault: "Over eight speakers the gain, 123.3 to 119.0, is not significant; significance ... appears only for the five speakers kept by classifier accuracy above 50% (Sec. 5.2.2)".
    Evidence: the ten speakers had already been cut to eight by dropping 01 and 07 for near-chance classification and tracking (Sec. 5.2.1). The non-significance over eight speakers and the poor-speaker result are the authors' own statements ("small but not statistically significant improvements", Sec. 5.2.2).
    Fix: "Of ten speakers, two are dropped for near-chance classifiers (Sec. 5.2.1); over the remaining eight the authors report the gain, 123.3 to 119.0, as not significant..."
    The point that the Fig. 7 accuracies come after the even/odd split is fairly worded as an inference and fairly put as a question.

11. **minor — The M06 state-of-the-art cell names a different task.**
    Text at fault: table row M06, "LRW 500 words, 93.2% top-1 [3]; different task", and slots.json M06 `sota`.
    Evidence: rule 4 allows state-of-the-art cells only for the same task and condition, else "–".
    Fix: put "–" in the cell and slots.json. Keep LRW as context in the section text only.

12. **minor — The ICMI 2004 paper may not be a decoder.**
    Text at fault: Appendix, "articulatory-feature intermediate 6, of which 5 are by the target's authors (refs. 12, 21, 34, 35, 36...)".
    Evidence: the target describes ref. 34 only as a paper in which "each visual frame is independently labeled with a set of classifiers" (Sec. 1), which is frame classification. If it has no word or phrase recognition, the population rule (decoders only) excludes it, and the counts become 68 classified with 5 feature-intermediate (4 by the authors).
    Fix: check ICMI 2004 for a recognition result and adjust the counts and denominators.

13. **minor — The headline uses the synchronous figure, not the best one.**
    Text at fault: "a mean correct-word rank of 135.8 against 232.6".
    Evidence: the best word result is async with manual labels, 125.6 (p 5e-05; Table 2). That is the figure that compares with the 2005 best of 149.4.
    Fix: cite 125.6 (async) alongside 135.8, or use the async pair for the standing comparison.

14. **minor — verification_status contains process notes.**
    Text at fault: "Table 2 and Table 3 values were taken from the PDF tables, which the text layer omits."; "...are labelled from the target's own description."; "...is inferred from the split stated in Sec. 5.2.1."
    Fix: drop the first entry. Replace the second after reading the 2005 papers (finding 2). Make the third a plain statement of the Sec. 5.2.1 split.

15. **minor — Length.**
    Text at fault: the body before the Appendix is about 6,960 visible characters, at the 7,000 cap.
    Fix: findings 1, 2 and 6-7 add text, so trim by deleting finding 8's bullet and question and the duplicated LRW mention. Stay within 7,000 characters.

Count: 15 findings (4 major, 11 minor).

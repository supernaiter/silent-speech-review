Evaluator: a language model separate from the writer

# Evaluation: visual-speech-recognition-for-languages-with-limited-labeled-data-using-automatic-labels-from-whisper (arxiv-2309.08535)

Date: 2026-12-11. Inputs: the review .md, verdict.json, slots.json, .json, M02 audit, claims.md, notes.json, plan.json, linkedin.txt. Sources: the target's source text (arXiv v2; the numbers match v1), the sources for Ma et al. 2022 (arXiv 2202.13084 and the NMI version), Kim et al. 2023 (arXiv 2308.09311), Kim, Yeo et al. 2024 (arXiv 2401.09802), Burchi et al. 2024 (arXiv 2405.12983), CNVSRC 2023 (arXiv 2406.10313), MuAViC (arXiv 2303.00628), Gimeno-Gómez 2025 (arXiv 2502.00464), Crossref, and arXiv first-version dates.

Gate re-run: check_review.py returned 0 FAIL, 0 WARN, with 6,933 body characters.

## Headline checks

- **Standing at publication.** The paper copies all four Ma et al. 2022 rows and checks out against them: Es 56.30, It 57.40, Fr 66.20, Pt 61.50 (best of ten runs, with an LM) against 45.71, 51.79, 58.30, 47.89. The ten-run means are worse: Es 56.6±0.3, It 57.9±0.7. So the lead is sound and stays conservative. The margins of 5.61 to 13.61 points and the Kim et al. 2023 gains of 0.33 to 2.94 points are correct. A CER comparator is missing (finding 1).
- **Today.** The 42.7 / 49.7 / 55.2 / 50.6 figures (Es / It / Fr / Pt) are confirmed in Kim, Yeo et al. 2024, Table 7. I found no stronger later visual-only mTEDx result. Gimeno-Gómez 2025 cites "around 46% WER" for this paper. Burchi 2024, mWhisper-Flamingo, Zero-AVSR and XLAVS-R report audio-visual or ASR results only.
- **M02 `ahead`.** I hunted for counterexamples: Ma 2022 (automatic transcripts for English AVSpeech only), Afouras 2020 (English), Auto-AVSR (English, [concurrent]), AV-HuBERT (self-supervised, English), LIBS/Hearing Lips 2019 (ASR-teacher distillation on Mandarin CMLR, but with human labels), MuAViC (human TED transcripts) and CNVSRC 2023 (Mandarin VSR training labels from Paraformer ASR plus a human check, released 2023, [concurrent]). None of these is a prior non-English VSR system trained on recogniser transcripts of unlabelled video. The verdict holds as a first demonstration against prior work. It needs the naming and labelling fixes in findings 3 to 5.
- **Slug length.** The slug has 101 characters. writer_common.txt sets no length rule. On origin/main, many review slugs are longer than 100 characters and keep the full title (for example, wesper-... at 108 and a-novel-approach-... at 123). Only some longer titles are cut at about 100 characters. The slug is the untruncated title, and linkedin.txt uses it consistently, so this is not a defect.

## Findings

1. **minor. A concurrent-or-prior CER comparator is left out of the standing.**
   - Text at fault (Verdict): "set the best visual-only word error rate (WER) on mTEDx in all four of its languages".
   - Evidence: Table 4 of the target also lists Zinonos et al. ([31]; arXiv 2303.09455, first public 2023-03-14). It reports CER only: Es 32.80, It 35.10, Fr 43.30, Pt 38.70. The target gets 25.90, 29.83, 37.85 and 29.74. 2023-03-14 is one day before the ±6-month boundary of 2023-03-15, which makes Zinonos a **prior** work.
   - Fix: add one clause to `standing.prior_best`, and optionally to the M02 state-of-the-art line, for example "and the best prior CER, Zinonos et al. 2023 (Es 32.80% CER vs 25.90%)". Add the reference.

2. **minor. The concurrent/prior window is applied at month granularity, so two prior works are misfiled.**
   - Text at fault (Appendix and extra.json): "first public before 2023-03" / "window": "prior before 2023-03; concurrent 2023-03 to 2024-03".
   - Evidence: the target was first public on 2023-09-15, so the boundary is 2023-03-15. MuAViC (arXiv 2303.00628, 2023-03-01) and Zinonos (2023-03-14) are both prior. The audit excludes both as "[concurrent] or [later]". Both use human mTEDx/TED labels, so the usual-approach count becomes 26 of 26 and the verdict does not change.
   - Fix: set the cutoff to 2023-03-15, re-decide those two candidates, and update the count and denominator in the M02 section, Appendix, slots.json and extra.json.

3. **minor. Burchi et al. is labelled [later] but is [concurrent].**
   - Text at fault (reference 9 and Appendix): "[later] adopter: Burchi et al. 2024".
   - Evidence: arXiv 2405.12983 v1 is dated 2024-03-14, 5 months 29 days after 2023-09-15. Its ICASSP 2024 publication came in April 2024. The first public date sets the label.
   - Fix: change the label to [concurrent] in the reference list, Appendix, refs.json and the audit `read_fulltext` timing.

4. **minor. The closest non-English precedents are missing.**
   - Text at fault (M02): "None of the 24 prior non-English studies did so (Appendix), and the closest [concurrent] work [3] still trained on human mTEDx labels."
   - Evidence:
     - Hearing Lips (Zhao et al., AAAI 2020; it is in the population and labelled human) distils a speech recogniser into a Mandarin lip reader on CMLR. This is the earliest non-English use of an ASR model as a training signal, but it uses human labels.
     - CNVSRC 2023 (arXiv 2406.10313, Sec. 2.3) trains Mandarin VSR on CN-CVS text produced by "a Paraformer-based ASR system" with a manual check that keeps CER below 2%. This is a [concurrent] non-English recogniser-label pipeline. Its human check is what separates it from this paper.
   - Fix: add one sentence naming both, labelled prior and [concurrent], and explain why neither removes the first-demonstration credit (one has human labels plus distillation; the other is human-checked and concurrent).

5. **minor. The authors' own priority claim is not credited.**
   - Text at fault (Verdict and M02): the "ahead" sentences give the first-demonstration finding as the review's own result.
   - Evidence: Sec. 1, contribution 1: "This is the first work exploring VSR for low VSR resource languages by using an automatic labeling process."
   - Fix: quote the claim with its location and state that the search confirms it against prior work.

6. **minor. Standard deviation is called "spread", and it is moved across languages.**
   - Text at fault: "that system's spread over ten runs is 0.3 points in Spanish and 0.7 in Italian [2]" and "lies inside the 0.7-point run spread known for this benchmark [2]".
   - Evidence: Ma et al. give the mean±SD over ten runs: Es 56.6±0.3 and It 57.9±0.7. The 0.7 is the Italian SD of a different system, used here for a Portuguese delta.
   - Fix: say "standard deviation over ten runs (Es 0.3, It 0.7 points)". For the Portuguese 0.63-point gain, write "comparable to the 0.3 to 0.7-point run-to-run standard deviation Ma et al. report on mTEDx", worded as an inference.

7. **minor. The "label-matched" credit ignores a mismatch in training hours.**
   - Text at fault: "the paper's human-label-only rows (Table 5: French 65.25%, Italian 60.40%, Spanish 59.91%) are Kim et al.'s baseline rows (65.25%, 60.40%, 59.90%), the same English-pretrained Conformer [3]".
   - Evidence: Kim et al. train these baselines on 86 / 47 / 74 / 93 h (Fr / It / Es / Pt; their Tables 14 to 17). The target's Table 5 gives 85 / 46 / 72 / 82 h for rows with identical WERs. For Portuguese, 59.45% appears in both with 93 h against 82 h. So the rows are either copied or the hours are counted differently. The sameness claim holds for the WER values, not for the training data.
   - Fix: add "with training hours stated differently (Pt 93 h in Kim et al., 82 h here)". Add a question for the authors on whether Table 5's MT rows were retrained or copied.

8. **minor. An inference is stated as fact.**
   - Text at fault: "The test pools only the four mTEDx languages (Sec. 2.3), far easier than YouTube video in many languages".
   - Evidence: Sec. 2.3 says "we discard the transcriptions of mTEDx and mix training data from all languages". It does not say whether the other mTEDx languages (ar, de, el, ru, en) were in the pool. Table 2 lists only the four. The "far easier" comparison is the reviewer's judgment.
   - Fix: "Table 2 reports only the four target languages, so the pool appears limited to them; language identification over a pool of four is plausibly easier than over YouTube video in about a hundred languages."

9. **minor. Ma et al.'s use of English automatic labels is narrowed.**
   - Text at fault: "Ma et al. used language identification to select 641 h of English AVSpeech and added it to their Spanish and Mandarin systems [2]".
   - Evidence: Ma et al. also pre-train their Italian, French and Portuguese mTEDx models on the 1,459 to 1,546 h set that includes this AVSpeech portion. Table 4 of the target lists a 1,459 h pre-training set for all four Ma rows.
   - Fix: "...and used it in pre-training for every non-English system, including the four mTEDx languages".

10. **minor. The state of the art "today" is a concurrent work under a different training condition.**
    - Text at fault (M02 state of the art and standing.today): "one multilingual model trained on this paper's released labels".
    - Evidence: Kim, Yeo et al. 2024 (first public 2024-01-18, [concurrent]) also pre-trains a multilingual AV-HuBERT on 5,512 h, against 3,448 h here (their Table 7). The review already labels the work [concurrent], but it does not state the extra pre-training data that decides part of the 2 to 3-point gap.
    - Fix: add "with multilingual self-supervised pre-training on 5,512 h (3,448 h here)" to the M02 state-of-the-art line and to `standing.today`.

11. **minor. Process notes appear in published JSON.**
    - Text at fault (extra.json `verification_status` and `<slug>.json`, lines 92 and 93): "...best later mTEDx result found in the collection; systems outside the collection were not compared." and "...because no source text is in the collection."
    - Evidence: these are process notes about the search scope, which writer_lessons bans in JSON values. They also call the 2024 model "later" while the text labels it [concurrent].
    - Fix: replace them with factual lines, for example: "State of the art on mTEDx visual-only WER: Kim, Yeo et al. 2024 [concurrent]; no later visual-only mTEDx result reports lower WER." and "Eleven of the 26 prior studies are labelled from their corpus description."

12. **minor. A population boundary is applied inconsistently.**
    - Text at fault (Appendix inclusion rule): "Isolated-unit classification ... fixed commands ... are excluded". The included list contains lrec22-ciavsr, "CI-AVSR: A Cantonese Audio-Visual Speech Dataset for In-car Command Recognition".
    - Evidence: the title states fixed-command recognition, which the boundary excludes. One included record (isca-su18b_interspeech) has its pid as its title. Neither changes the verdict.
    - Fix: re-decide CI-AVSR against the rule, or note the boundary case. Give isca-su18b its real title. Update the denominator.

Citations: all nine DOIs match their titles and pages in Crossref (target 10471-10475; NMI 4(11) 930-939; ICCV 15313-15325; MM'24 1311-1320; ICASSP 2020 2143-2147; MMAsia 1-6; OLKAVS 6385-6389; Auto-AVSR; Burchi 10211-10215). All arXiv ids match their titles. Format: English only, no banned or pipeline words before the Appendix, `short` has no slot codes, there is no M12 section, and state-of-the-art cells are "–" except M02. claims.md has no unfilled rows, and linkedin.txt is consistent with the body.

Count: 12 findings, 0 major, 12 minor.

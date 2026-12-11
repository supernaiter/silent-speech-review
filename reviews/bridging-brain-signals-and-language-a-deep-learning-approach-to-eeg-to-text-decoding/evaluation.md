Evaluator: a language model separate from the writer

# Evaluation: bridging-brain-signals-and-language-a-deep-learning-approach-to-eeg-to-text-decoding (arxiv-2502.17465)

Version check: the wiki source is arXiv:2502.17465v1 (source/manifest.json, sha256 e596c846...), the target article itself. Every Table IV/V value, the 8.89/8.88 and ROUGE-2 9.60 discrepancy, the "very close" / GPU-RAM passage (p. 12), the empty GPT-4 prompt (p. 11), the ablation item (Sec. VI, p. 16), the Sec. VII claim (p. 17), the objectives (p. 3) and the Table VI example check out against the text. Arithmetic checked: 0.47, 0.74/0.48/0.36, 42.34/11.6 = 3.65, 1.38, 1.62. All ten BART scores in Table IV are below the Table V Amrani values. Citations checked (DOIs and arXiv ids for Amrani JBHI 30(4):3593-3600, 2026; EEG2Text BigData 2024 pp. 1824-1833; Jo Sci Rep 16:350, online 2025-12-01; Wang and Ji AAAI 36(5); Yin EMNLP 2025 main; DELTA NeurIPS 2025 workshop; SemKey authors): all match. Body 6,897 characters by the gate's count; no banned pipeline words before the Appendix; `short` has no slot codes.

## Findings

1. **major. Yin et al.'s input control and free-running reruns are dated to the wrong version, so the M12 prior counts and the stated `behind` basis are wrong.**
   Text at fault: "3 of the 10 earlier open-vocabulary EEG or MEG text decoders ran a random-, noise- or shuffled-input control" (Verdict); "5 of the 10 earlier decoders state free-running test output and 3 run a random-, noise- or shuffled-input control (Appendix): Jo et al. ... Yin et al. (shuffled input: 51.12% against 50.02% BLEU-1)" (M12); "Behind on the best comparable work: three earlier decoders ran an input control"; table cell "Free-running test output stated (5)"; slots.json M12 note "3 of 10 earlier decoders ran an input control"; extra.json `input_control_n: 3`, `usual_n: 5`; Appendix "free-running test output stated 5; random-, noise- or shuffled-input control 3 (Jo et al., Yin et al., MAD)"; reference 8 "Prior; ZuCo reruns with and without teacher forcing; shuffled-input test".
   Evidence: the wiki copy of Yin et al. is arXiv:2312.10987**v4** (25 Aug 2025, EMNLP 2025 version). The shuffled-input test (Table 4) and the with/without-teacher-forcing reruns (Appendix E, Table 6, which itself opens "Jo et al. (2024) pointed out...") are in v4 only. v1 (18 Dec 2023, "Data Contamination Issues in Brain-to-Text Decoding") and v3 (14 Jun 2024) contain no shuffle, noise or teacher-forcing experiment (no match for "shuffl" or "teacher" in v1; none for "shuffl" in v3). v4 is six months after the target's v1 (2025-02-11), so for the target's time these designs are [later], not prior. Jo et al. v1 (10 May 2024) and MAD v1 (3 Jun 2024, Gaussian-noise input, p. 9) are confirmed priors.
   Corrected counts at the target's time: input control 2 of 10 (Jo et al., MAD); free-running test output stated 4 of 10 (MEG semantic reconstruction, NeuSpeech, Jo et al., MAD). The input-control basis then has only 2 earlier works and fails the "at least 3" rule.
   Fix: restate M12 `behind` on the generation-mode design (4 of 10 earlier decoders state free-running output; best one, Jo et al., read). Mention input controls as 2 of 10. Relabel Yin et al.'s shuffled-input and teacher-forcing reruns as [later] (v4, 2025-08), and move the "51.12% against 50.02%" example out of the prior list or label it [later]. Update the Verdict, M12, table cell (4), slots.json note, extra.json (`usual_n` 4, `input_control_n` 2), the Appendix tally and reference 8's label.

2. **major. The EEG2TEXT standing anchor is not the same data, so it cannot be a "best earlier result" for this headline.**
   Text at fault: "and EEG2TEXT (45.2% and 14.1%) [[3]]" (Verdict, first sentence); verdict.json/extra.json `prior_best` "...; EEG2TEXT 45.2% / 14.1%".
   Evidence: EEG2TEXT v1 (arXiv:2405.02165, Sec. 4.1) evaluates on ZuCo 1.0 only ("12 healthy adult native English speakers ... two standard reading tasks and a task-specific reading task") and pre-trains on the Image-EEG dataset. The target's headline uses ZuCo 1.0 + 2.0 (30 subjects, SR v1.0 + NR v1.0 + NR v2.0, the `standing.task` field). Different subjects, task combination and extra data mean this is not a matched comparison under rule 1. Amrani et al. (42.75/9.56, same tasks, reprinted by the authors) is the matched prior. Other BART decoders on SR v1.0 + NR v1.0 + NR v2.0 before 2024-08 are lower: E2T-PTR 42.09 / 8.99 (arXiv:2402.17433, Table 2) and BELT 42.31 BLEU-1 (arXiv:2309.12056 abstract).
   Fix: drop EEG2TEXT from the standing sentence and `prior_best`, or keep it only with its conditions stated ("on ZuCo 1.0 with image-EEG pre-training, not the target's task set"). Keep Amrani et al. as the anchor.

3. **major. The "today" anchor is not the best free-running result, and its condition is not stated.**
   Text at fault: "while free-running ZuCo decoding reaches 21.93% BLEU-1 (DELTA [later]) [[5]]" (Verdict); verdict.json `today` "free-running ZuCo decoding 21.93% BLEU-1 (DELTA)".
   Evidence: SemKey [7], which the review read, reprints GLIM at 26.32 / 10.67 / 3.96 / 1.86 BLEU-1 to BLEU-4 under "Without Teacher Forcing" on ZuCo. SemKey's caption says it prioritises values from the original papers. GLIM (arXiv:2505.17099, May 2025) is concurrent with the target and earlier than DELTA (Nov 2025). Yin et al. v4 Table 6 also reports 22.02 free-running BLEU-1 (UniCoRN, leaky split d). DELTA's 21.93 is on SR v1.0 + NR v1.0 + TSR v1.0: its BART/T5 baselines (13.69 / 16.64) are Jo et al.'s Table 2 values for that combination. That is not the target's SR/NR v1.0/NR v2.0 set.
   Fix: name the best free-running value with its conditions, e.g. "free-running ZuCo decoding reaches about 26% BLEU-1 (GLIM [concurrent], as reported in [7])", or keep DELTA but state its task set and drop "reaches" as a ceiling. Update verdict.json `today` to match.

4. **minor. "Below the best" rests on a gap the review elsewhere calls noise.**
   Text at fault: "the paper stood below the best earlier results: Amrani et al. ... (42.75% and 9.56%...)" (Verdict). Compare M06: "The 0.47 point gap, one run per backbone, is below the ±1.1 spread Jo et al. report for BART."
   Evidence: the BLEU-1 gap to Amrani is 0.41 points, a smaller gap than the 0.47 the review dismisses. All ten metrics fall the same way, but they come from one run of a correlated set.
   Fix: "matched but did not exceed Amrani et al. (42.34% vs 42.75% BLEU-1, 8.88% vs 9.56% BLEU-4; all ten scores slightly lower, one run)". Keep `at_publication` as "below the best" or change it to "at the level of the best". Either way, word the gap in the same terms as M06.

5. **minor. Jo et al.'s spreads are from the 2025 journal version, not the prior version.**
   Text at fault: "Jo et al. had already compared backbones on the same ZuCo tasks, with spreads and random input [[4]]" (Verdict); "below the ±1.1 spread Jo et al. report for BART" (M06).
   Evidence: arXiv v1 (10 May 2024) Table 3 already has BART/Pegasus/T5 with and without teacher forcing and with random input, with the same point values (BART w/tf random/random 41.61 / 8.40; T5 w/tf 46.03; BART free-running 11.58; T5 16.76). It has no ± spreads; those appear only in the Sci Rep version (online 2025-12-01).
   Fix: drop "with spreads" from the prior claim. Label the ±1.1 as from the journal version [later], or cite v1 values for the prior claim.

6. **minor. The Table VI inference is marked as arithmetic, and the M12 "undoes" sentence states a cross-model transfer as fact.**
   Text at fault: "Table VI outputs keep the reference's word positions with substituted words (...), the pattern of teacher-forced decoding<!--calc-->." Also: "This undoes the abstract's comparative claim and the Sec. V backbone ranking: neither is distinguishable from a model that saw no EEG."
   Evidence: the position-locked output is a qualitative inference, not a calculation, so `<!--calc-->` is misused. The paper never states its generation mode. Jo et al.'s random-input result is for the Wang and Ji word-level encoder, not the Amrani raw-EEG encoder with a subject layer that the target uses. Also, the abstract's comparative claim ("higher ... when compared to current methods") is already contradicted by the paper's own Tables IV/V, as the review says in the Verdict and in "claims outrun". The conclusions the missing control actually undoes are the abstract's "The research proves how this framework functions as an effective approach to generate meaningful and correct texts" and Sec. IV's "The model effectively decodes named entities".
   Fix: remove the calc marker. Word the inference as such ("matches the position-locked output of teacher-forced decoding, which suggests..."). Retarget the M12 "undoes" sentence at the effectiveness and named-entity claims (quote them in full with locations). Make the random-input point conditional ("if decoded with teacher forcing, the headline is within 0.8 points of...").

7. **minor. A caveat and a claim are credited to the reviewer instead of Jo et al.**
   Text at fault: "Because the T5 advantage survives random input, a backbone ranking on this protocol measures language-model priors, not EEG decoding." (M06)
   Evidence: Jo et al. state this themselves: "This advantage reflects specific linguistic knowledge from T5's pretraining rather than superior neural decoding capabilities" (journal Results; v1 p. 4 has the same content: "suggesting its text generation capabilities are heavily...").
   Fix: attribute it: "Jo et al. read the T5 advantage, which survives random input, as language-model priors rather than EEG decoding [[4]]".

8. **minor. The BLEU-ordering inconsistency is overstated.**
   Text at fault: "Table IV repeats that ordering at BLEU-1 (T5 42.81% against BART 42.34%), yet Sec. IV reads Fig. 6 as 'the BART model has best BLEU'."
   Evidence: BART leads T5 on BLEU-2, -3 and -4 (25.26/14.91/8.88 vs 25.21/14.4/8.1). The Sec. IV statement is true for three of four BLEU orders.
   Fix: "T5 leads at BLEU-1 (42.81% vs 42.34%), BART at BLEU-2 to -4, all within one run; Sec. IV's 'best BLEU' ranking is not supported by a difference beyond run spread."

9. **minor. The prior population misses known BART decoders on ZuCo.**
   Text at fault: Appendix "Prior population: 10 unique studies (...)"; "7 of the 10 earlier ... decode with BART".
   Evidence: these are absent from the population (and the wiki): UniCoRN (arXiv:2307.05355, Jul 2023; cited by Jo et al. v1 as [3], and rerun on ZuCo by Yin et al.), BELT (arXiv:2309.12056, Sep 2023, BART, 42.31 BLEU-1) and E2T-PTR/CET-MAE (arXiv:2402.17433, Feb 2024, BART, 42.09/8.99 on SR v1.0 + NR v1.0 + NR v2.0). BELT-2 (arXiv:2409.00121, 28 Aug 2024, 52.2 BLEU-1 on ZuCo per its abstract) is [concurrent] and not mentioned. Verdicts do not change: BART becomes about 10 of 13, and none ran an input control or stated free-running output (E2T-PTR names teacher-forcing reliance as a limitation).
   Fix: add the three to the population as studies with no source text, labelled from their abstracts and result tables, and recompute the denominators. Optionally note BELT-2 as [concurrent].

10. **minor. Known-item recall is the stored topic-table value, not this review's run.**
    Text at fault: "Known-item recall: the topic table's earlier seed set gives 0.89." (M12 Appendix), and "gives 1.0" (M06).
    Evidence: 0.89 is the `known_item_recall` stored under the earlier review's `tally` in the M12 audit. Writer lessons require this review's own run.
    Fix: compute recall over this review's own known items (e.g. the decoders the target and Jo et al. cite) and report that.

11. **minor. Wording and punctuation slips.**
    - "Jo et al. [[4]](#ref-4) Yin et al." (M12 usual approach) is missing a separator. Fix: "Jo et al. [4]; Yin et al. ...".
    - Appendix: "Read in full besides the target: [[4]] and [[8]] at the passages that decide each design" contradicts itself. Fix: "Read at the passages that decide each design: [4], [8]; read in full: [7]".
    - "The authors concede 30 English-speaking subjects (p. 14)": p. 14 gives "30 total across both datasets"; the English-only limitation is on p. 15-16 ("subjects were reading in English"). Fix the location to "pp. 14-16".

Count: 11 findings (3 major, 8 minor).

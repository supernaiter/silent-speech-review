Evaluator: a language model separate from the writer

Target checked against the wiki copy at papers/doi-10.64898-2026.04.02.715749-cocontrol/source/text.txt (bioRxiv v1, posted 6 Apr 2026; it is the target article). Comparators were checked at their passages in the wiki copies of arXiv 2507.02800, 2412.17227, 2603.14002, 2311.03611 and in the target's own reference list.

## Findings

1. **Major. The M12 "ahead" basis and the standing claim ignore calibration priors that the target itself cites.**
   - Text at fault: "no earlier speech or language decoder in any signal measures confidence calibration (Appendix)" (M12, State of the art); "have no earlier counterpart in any signal (Appendix)" (Verdict); verdict.json `basis`: "no earlier speech or language decoder in any signal, measures confidence calibration"; "The closest prior [8]".
   - Evidence: the target's reference list cites earlier speech and language decoders that measure or manipulate confidence calibration: [89] Yu, Li & Deng, "Calibration of confidence measures in speech recognition", IEEE TASLP 19(8), 2011; [86] Kumar & Sarawagi, "Calibration of encoder decoder models for neural machine translation", 2019; [85] Jagannatha & Yu, "Calibrating structured output predictors for natural language processing", ACL 2020; [84] Kuleshov & Liang, "Calibrated structured prediction", NeurIPS 2015. [88] Wullach & Chazan, "Don't be so sure! Boosting ASR decoding via confidence relaxation", AAAI 2023, changes ASR output confidence to improve decoding, which is the closest counterpart of the confidence-only interventions. The authors themselves say "We extend two metrics" (Abstract). Yu et al. 2011, which calibrates word-level ASR confidence, is a closer prior than [8], which only temperature-scales an LLM.
   - The `ahead` verdict itself holds as a first demonstration in brain-to-text decoding. No prior intracortical, ECoG or EEG speech decoder in the collection reports a calibration measure, and the diagnosis is repeated on two participants. It does not hold "by design" with "no earlier counterpart in any signal".
   - Fix:
     - Bound the claim to neural (brain) speech and text decoders.
     - Change the verdict wording to "ahead as the first demonstration in brain-to-text decoding of word-level calibration analysis from speech recognition [Yu et al. 2011, cited by the target as [89]]".
     - Name [84]–[89] through the target's citation as the method's origin, and replace "closest prior [8]" with Yu et al. 2011, or add it.
     - Apply the same change to verdict.json `basis` and the M12 Appendix line.

2. **Major. The best earlier holdout WER is wrong.**
   - Text at fault: "where the best earlier word error rate was 5.8% [[2]]" (Verdict; verdict.json `today`; <slug>.json long take).
   - Evidence: Feghhi et al., "Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding" (arXiv 2507.02800, v1 July 2025, NeurIPS 2025) is the target's ref [53]. Its Table 1 reports 5.68% on the Brain-to-Text '24 set with a fine-tuned Llama 3.1 8B, from one run (N = 1). The authors call this "on-par with the best performing entry". [2] itself reports DCoND-LIFT at 5.77% (Sec. 5.2). Both are prior: first public before 2025-10 and more than 6 months before 2026-04.
   - Fix: "the best earlier word error rates were 5.68% (one run, [Feghhi et al. 2025]) and 5.77% [2]". Add the reference, labelled prior.

3. **Major. The M07 count is wrong: 5 of 6, not 4 of 6.**
   - Text at fault: "while 4 of 6 earlier benchmark decoders add a large language model" (Verdict, LinkedIn); "4 of 6 earlier holdout-scored decoders" (M07); table cell "of 6 (4)"; Appendix "adding one study (n-gram search, language-model stage not stated)" and "n-gram only or not stated 2"; slots.json M07 `matched: 4`.
   - Evidence: the study added to the population is arXiv 2507.02800, and it uses an LLM stage. Its Table 1 has a "Fine-tuned LLM" column (5.68% with Llama 3.1 8B), and Sec. 4.2 says "We fine-tuned Llama 3.1 8B (20) on the outputs of 10 seeds". Its 5-gram setup also includes "second-pass rescoring using an unpruned LM and large language model (LLM)" (Sec. 4.1).
   - Fix: change the count to 5 of 6 everywhere, including the slug-suffixed tally keys in the M07 audit and `matched` in slots.json. Correct the Appendix description of the added study.

4. **Major. The M07 `behind` verdict does not fit the paper's aim, and its supporting sentence is an unsupported inference.**
   - Text at fault: "Behind against the best comparable work [[2]]; four earlier studies meet the condition." and "rests on n-gram word-error reductions of 0.222 against 0.184 (Sec. 3.3), a stage that rescoring later overrides."
   - Evidence, population: the six comparators are holdout-scored systems tuned for WER. The target is an offline analysis of decoder uncertainty, and the stage it studies (lexicon WFST with n-gram beam search) is the first pass of every one of those pipelines, as in [5], [6] and the [2] baseline. Its top-K and top-100 results (Sec. 3.2, Fig. 4) are the n-best lists that LLM rescorers consume.
   - Evidence, "overrides": rescoring re-ranks the n-gram hypotheses rather than replacing them, so better first-pass lists feed it. The review cites no result showing the n-gram gain vanishes after rescoring.
   - Evidence, uncredited authors' statement: the authors treat LLM rescoring explicitly and set it aside. They write that systems "rely on additional large models for rescoring or rewriting [47,53,57,58]. While effective, this approach often incurs substantial computational cost and shifts increasing responsibility to large language models" (Sec. 4.2). The review does not credit this.
   - Fix: change M07 to `standard`, with the n-gram first pass as in [5] and [6]. Move the point to "Where the claims outrun the evidence": the Abstract's "effective integration with independently trained language models" is shown only for n-gram search, and the authors set LLM rescoring aside (Sec. 4.2). Drop "a stage that rescoring later overrides". If `behind` is kept, state the paper's aim, credit Sec. 4.2, and use the corrected 5 of 6.

5. **Major. The M06 evidence leaves out results that favour cross-entropy, and the contradiction with the abstract is overstated.**
   - Text at fault: "only resolution (0.022 vs 0.017) improves" (M06); "doubles frame calibration error<!--calc-->, against the abstract's 'without degrading decoding accuracy'" (Verdict).
   - Evidence, other gains: cross-entropy also improves AUPR ("CTC 0.426± 0.016 vs CE 0.469± 0.006", Sec. 3.3) and the LM-integration gain ("ΔWER: 0.222 for pCE vs 0.184 for pCTC", Sec. 3.3). Under channel dropout and drift, "CE-trained models exhibit increased uncertainty as accuracy deteriorates" while CTC stays confident (Sec. 4.2, Fig. 6B). That is the paper's strongest evidence for cross-entropy, and the review omits it.
   - Evidence, the contradiction: it holds for PER (0.212 ± 0.009 vs 0.232 ± 0.002, beyond the spreads) and for frame accuracy. The authors themselves call the gap "slightly lower PER" and "comparable recognition accuracy" (Sec. 3.3). End-to-end WER for cross-entropy alone is shown only in Fig. 5D–E, with no number in the text. The "more reliable" half of the abstract sentence is the clearer contradiction, since the paper defines reliability as calibration (Sec. 3.1) and ECE rises from 0.025 to 0.051.
   - Evidence, the "frame" label: the text does not say whether the 0.025 and 0.051 values are frame- or word-level, or which participant they come from. Calling them frame-level is an inference.
   - Fix:
     - Replace "only resolution improves" with "resolution (0.022 vs 0.017) and AUPR (0.469 vs 0.426) improve, and confidence falls with signal degradation (Fig. 6B)".
     - Word the contradiction as "raises phoneme error from 0.212 to 0.232, which the authors call slight, and doubles calibration error<!--calc-->, against the abstract's 'significantly more reliable ... without degrading decoding accuracy'".
     - Drop "frame" or mark it as an inference.

6. **Minor. The review misses an internal inconsistency in the metric definitions that bears on the headline numbers.**
   - Evidence: Eq. 14 and Eq. 17 define ECE as an unweighted sum of |accuracy − confidence| over B bins, not the bin-averaged ECE that the paper attributes to [63]. Eq. 15 and Eq. 16 define mean accuracy as a sum over bins (ā = Σ_b â_b), which can exceed 1. The number of bins B is not stated. The word-level values 0.258 and 0.155, quoted as the standing figures, therefore scale with B and cannot be compared with ECE values elsewhere.
   - Fix: add a bullet to "Where the claims outrun the evidence" and ask the authors for B and whether ECE is averaged.

7. **Minor. The review misses a figure-panel inconsistency.**
   - Evidence: Sec. 3.1 says "(Fig. 3B for T12, Fig. 3C for T15)", but the Fig. 3 caption assigns B to T15 and C to T12.
   - Fix: add it to the Questions (or the claims list) if space allows.

8. **Minor. Process and scope wording appears before the Appendix.**
   - Text at fault: "none of the 13 earlier intracortical sentence decoders with source text" (Verdict) and "all 13 earlier intracortical sentence decoders with source text" (M12). The same phrase appears in verdict.json `basis` and the long take.
   - Evidence: "with source text" is a collection-scope qualifier (review-format principle 3).
   - Fix: write "none of the 13 earlier intracortical sentence decoders examined (Appendix)" and leave the text-availability detail to the Appendix.

9. **Minor. The body is over the length limit.**
   - Evidence: the text from "## Verdict" to "## Appendix" is 7,058 characters, above the 7,000 limit.
   - Fix: trim it, for example by shortening the M07 section once finding 4 is applied.

10. **Minor. The M06 state-of-the-art cell compares a different condition.**
    - Text at fault: "5.01% WER, B2T '24 holdout [[3]] (2026)" in the M06 row, and the M06 "State of the art" line.
    - Evidence: the component is the training objective and its effect on calibration. The target reports no holdout WER, and LightBeam's 5.01% comes from a CTC decoder with LLM merging of seed candidates, not from a training-objective comparison. This is not the same task and condition.
    - Fix: use "–" in the table and say in the prose that no matched calibration result exists.

11. **Minor. Earlier BCIs already used decoder confidence for confirmation or abstention, and this is uncredited.**
    - Evidence: the review rightly limits "first" to measuring calibration. However, the paper's co-control framing (Fig. 1: flagging errors and gating actions by confidence) has non-invasive BCI precedents. ERP spellers stop or abstain dynamically when the classifier posterior passes a threshold (for example, Schreuder et al., J. Neural Eng. 2013, dynamic stopping). None of these measures calibration, so the M12 verdict stands.
    - Fix: optionally add one clause to M10 or the M12 section, so readers do not take "first" to cover using uncertainty as a control signal.

12. **Minor. The LinkedIn text is inconsistent with the review.**
    - Text at fault: "and the confidence-only interventions are a clean design"; "4 of 6 earlier benchmark decoders".
    - Evidence: the body argues that the oracle intervention "is not a calibration bound" but a ceiling on error localisation. The count should be 5 of 6 (finding 3). "Are the first to measure it" is acceptable only because it is limited to brain-to-text decoders.
    - Fix: replace the clause with "the confidence-only interventions isolate uncertainty from accuracy, though the oracle bounds error localisation rather than calibration", and change the count to 5 of 6.

13. **Minor. The JSON fields and the M12 audit contain wrong or process content.**
    - Text at fault: in <slug>.json `en`, "speaker": "Not stated", "session": "Not stated", with `task` and `key_result` empty. In the M12 audit `tally.state_of_the_art`: "rapid-calibration neuroprosthesis", 32 wpm, "ledger only", "not yet confirmed".
    - Evidence: Sec. 2.1 states the participants (T12, T15) and the recording days (19 and 45). The audit's state-of-the-art entry is a keyword false positive (a decoder-recalibration speed figure, not a calibration measure) and carries process wording.
    - Fix: fill the `en` fields from Sec. 2.1, set the M12 audit state of the art to null, and remove the process wording.

## Checked and correct

- Quotes and numbers checked against the paper:
  - 0.817 vs 0.970 frame confidence; ECE 0.027/0.011 (frame) and 0.258/0.155 (word); PER 0.212 ± 0.009 vs 0.232 ± 0.002; RES 0.017 vs 0.022; ECE 0.025 vs 0.051.
  - ΔOC-UA 0.079 on T12 after LM integration; fusion gains 0.006/0.011/0.006.
  - The quotes "not a realizable algorithm" and "an upper bound achievable via post-hoc calibration" (Sec. 2.8), and "without degrading decoding accuracy" (Abstract).
- Fan et al. [9]: "on par with a CE-trained" is at Sec. 3.1.
- LightBeam reports 5.01% (mean across seeds, noncausal Transformer). Its arXiv 2603 date makes it correctly [concurrent].
- The critique of the oracle as an error-localisation ceiling and the forced-alignment confound are sound. The absence of any statistical test is confirmed: the paper reports no p-values.
- DOIs, arXiv ids, venues and years for [1]–[9] match their titles.

13 findings: 5 major (1, 2, 3, 4, 5), 8 minor.

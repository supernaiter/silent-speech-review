Evaluator: a language model separate from the writer

# Evaluation: MultiAVSR (doi-10.20944-preprints202505.0540.v1)

Sources checked: target text (published Electronics version, wiki sc_text.txt; preprint v1 posted 8 May 2025 per preprints.org); SyncVSR (arxiv-2406.12233 text), USR (arXiv 2411.02256 abs page), USR 2.0 (arxiv-2602.19316 text), UASR-LLM (arxiv-2510.22961 text), Fast Conformer (arxiv-2405.12983 text), Llama-AVSR (arxiv-2409.12319 text), Omni-AVSR (arXiv 2511.07253 abs page); all DOIs resolved against Crossref.

Window: first public 8 May 2025, so [concurrent] = 8 Nov 2024 to 8 Nov 2025.

## Findings

1. **major. USR is prior work, not [concurrent], and is the best matched prior without a language model.**
   Text at fault: "the [concurrent] USR (21.5%) [[3]]" (Verdict); "as the [concurrent] USR does in a semi-supervised recipe [[3]]" (M03); Appendix "prior before 2024-11, [concurrent] 2024-11 to 2025-11"; ref 3 label "[concurrent]"; verdict.json `prior_best` "23.4% SyncVSR".
   Evidence: USR arXiv v1 was submitted 4 Nov 2024. That is 6 months and 4 days before the preprint (8 May 2025), so USR falls outside the ±6-month window. The window in the Appendix is set by month, which hides this. Target Table 2 lists USR at 1,759 h at 22.3% without LM, 21.5% with LM, and WildVSR 46.8/46.4. That makes USR, not SyncVSR (23.4%), the best prior result without LM under 3,000 h. The lead without LM is therefore 0.7 points at 1,759 vs 1,968 h (MultiAVSR has 209 more hours, one run, no spread reported for either), not 1.8 points. With LM, MultiAVSR's 21.0 vs 21.5 is a test-tuned margin (as the review already says). The authors' own word "concurrent" (Sec. 5.1) does not override the date rule.
   Fix: relabel USR as prior everywhere, including the ref label and the Appendix counts (prior 441, concurrent 59). Set the window by day. Change `prior_best` to USR 22.3% at 1,759 h (SyncVSR 23.4% at 1,992 h as the best near-matched-hours single-task result). Reword standing: "best without LM at under 3,000 h by 0.7 points over USR with 209 more hours, a margin no run spread supports; clear at 438 h (31.1 vs USR 34.3, SyncVSR 33.3) and 661 h (28.1 vs SyncVSR 30.4)."

2. **major. M03 design count and the "none sums per-task losses" statement are wrong once USR is prior.**
   Text at fault: "two of four such designs among 440 earlier studies"; "436 of 440 earlier ... The four others ..."; "None sums per-task losses (Appendix)"; Appendix "Prior one-model designs 4 of 440 (... summed per-task losses 0)"; slots.json M03 n=440, matched=436.
   Evidence: USR trains one model for A, V and AV with per-modality losses summed (it is the review's own description of ref 3). The target's Table 2 marks it "Multi-Task Training ✓" at 438 h and 1,759 h.
   Fix: prior one-model designs 5 of 441 (summed per-task losses 1: USR, semi-supervised). Separate models 436 of 441. Drop "None sums per-task losses". Say instead that MultiAVSR's new element is the fully supervised version of USR's summed-loss design. "Standard as a design" stays. The `ahead` verdict can still stand on the matched results at 438 h and 661 h against SyncVSR and USR, but the top-scale lead must be stated as the 0.7-point USR margin.

3. **major. The claim the review calls an overreach is quoted truncated, which turns it into a straw man.**
   Text at fault: '**"First supervised multi-task framework" (Sec. 2.3).**'
   Evidence: the full sentence in Sec. 2.3 reads "Although multi-task training itself is not new, we introduce the first supervised multi-task framework that surpasses all prior approaches on VSR while demanding substantially less compute budget." The authors concede prior multi-task work. Their "first" is qualified by "surpasses all prior approaches on VSR", and neither Makino et al. (33.6% at 30,000 h) nor Fast Conformer (44.0% from LRS3, 31.0% at 1,687 h) meets that qualifier. The abstract's "Unlike prior works which use separate models or complex semi-supervision" is the sentence that Makino and Fast Conformer actually contradict.
   Fix: quote the full Sec. 2.3 sentence and credit the authors' concession. Aim the overreach at the abstract sentence, and at "surpasses all prior approaches", which fails against USR's 21.5% with LM (a tie) and is only 0.7 points ahead without LM (finding 1).

4. **major. "Today" standing omits UASR-LLM's 20.9% at 1,759 labelled hours.**
   Text at fault: "the [concurrent] UASR-LLM 21.4% with a Qwen 2.5-7B decoder [[9]]"; verdict.json `today`: "[concurrent] UASR-LLM 21.4%"; "MultiAVSR's 21.6% is level with both".
   Evidence: UASR-LLM Table II, "1759h 1759h" block, reads "UASR-LLM-L (Ours)✓20.9". Its text says "With 1759h labeled data, our method achieves WERs of 20.9%". That row (all 1,759 h labelled, including automatic transcripts) is closer to MultiAVSR's condition than the cited 21.4% row (433 h labelled plus 1,326 h unlabelled). The review cites the weaker row of the same paper.
   Fix: cite 20.9% at 1,759 labelled hours (LLM decoder, so not the no-LM class), and say MultiAVSR's 21.6% is 0.7 points behind it <!--calc-->. Keep USR 2.0 Large 21.5% as the later no-LM reference.

5. **minor. Llama-AVSR is excluded for the wrong reason.**
   Text at fault: Appendix "Llama-AVSR 24.0% (Whisper encoder)".
   Evidence: Llama-AVSR's VSR rows use an AV-HuBERT video encoder ("Llama-AVSR A V-HuBERT V 48 1756 24.0"). Whisper is its audio encoder.
   Fix: "Llama-AVSR 24.0% (LLM decoder)". It would not beat 21.6% anyway.

6. **minor. The WildVSR prior comparison names the wrong best prior.**
   Text at fault: "on WildVSR (44.7% against 46.7% for the earlier RAVEn, Table 2)".
   Evidence: in target Table 2, USR (prior, finding 1) reads 46.8 without LM and 46.4 with LM. The best prior WildVSR under 3,000 h is therefore USR's 46.4.
   Fix: "44.7% against USR's 46.4% (with LM) and RAVEn's 46.7%". Note that USR's WildVSR figures were measured by the target's authors (Table 2 dagger mark).

7. **minor. Omni-AVSR is labelled [concurrent] but is later.**
   Text at fault: Appendix "[concurrent] 4 (USR with summed losses, UASR-LLM, Omni-AVSR, one sign, lip and audio model)".
   Evidence: arXiv 2511.07253 v1 was submitted 10 Nov 2025, after the 8 Nov 2025 window end.
   Fix: move it to [later]. Concurrent one-model designs become 2 (UASR-LLM and the sign/lip/audio model) after USR moves to prior. Later becomes 2.

8. **minor. Makino et al. is cited in more places than the review says.**
   Text at fault: "the paper cites Makino et al. only as a 30,000-hour row (Table 2)".
   Evidence: Sec. 2.2 also cites Makino et al. [31] as supervised learning "with over 90 thousand hours of proprietary VSR data". It does not mention that Makino's model handles the three inputs.
   Fix: "cites Makino et al. as a large-data supervised system (Sec. 2.2, Table 2) without noting that it serves all three inputs".

9. **minor. The M12 state-of-the-art cell uses a different condition.**
   Text at fault: M12 row "[[4]] 17.6% at 3,305 public hours".
   Evidence: M12 is the evaluation-repetition step, and the cell cites a WER above the 3,000-hour class. State-of-the-art cells are allowed only for the same task and condition.
   Fix: "–" (the 17.6% is already in the Verdict and M03 text).

10. **minor. The spread wording sets a single run against a three-seed mean.**
    Text at fault: "above SyncVSR's 0.5-point deviation" (Verdict); "each above SyncVSR's stated deviation" (M03).
    Evidence: SyncVSR reports a three-seed mean with "standard deviation smaller than 0.5". MultiAVSR reports one run per cell, with no spread. The comparison holds for SyncVSR's side only.
    Fix: "1.8 points, more than three times SyncVSR's stated seed deviation; MultiAVSR reports no repeated runs" <!--calc-->. Combine this with finding 1 for the USR margin.

Checked and correct: 21.6/21.0, 23.4/21.5, 31.1 vs 33.3, 28.1 vs 30.4, Table 1 values (42.0, 41.2, 32.2, 31.1), Table 3 β values, Table 4 SyncVSR 23.1/21.4 and the 8.1% recomputation, noise percentages across the abstract, Sec. 1 and Sec. 7, 47 vs 253 exaFLOPs, 274M parameters, 1,307 h, SyncVSR 1,323 h, Fast Conformer 44.0% (Table 6), USR 2.0 21.5%/17.6% and 656+2,649 h. All 11 DOIs match title, venue and year. The body is 6,716 characters, and no banned or pipeline words appear before the Appendix or in the JSON.

Count: 10 findings (4 major, 6 minor).

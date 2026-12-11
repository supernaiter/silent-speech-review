Evaluator: a language model separate from the writer

# Evaluation: DoubleHelix (arXiv:2607.29112, ACM MM 2026)

The checks below compare the review with the target's source text in papers/arxiv-2607-29112-doublehelix/source/text.txt, with the comparators' source texts and with arXiv and Crossref records. The version is right: the source is arXiv v1 (2026-07-31), and it carries the MM 2026 DOI on its first page.

What holds up:
- UASR-LLM 0.69% is confirmed at 1,759 h labelled (plus 1,759 h unlabelled) on clean LRS3 AVSR (Table II). arXiv v1 of 27 Oct 2025 already reports 0.69%. That date is more than 6 months before the target, so the result is prior.
- MMS-LLaMA uses beam 5, about 3.5 tokens/s and "Whisper" without a size (Sec. 4.2.2–4.2.3).
- AVGER reports 1.10 / 12.3 / 3.7 / 1.9, and 1.45 is its AV-HuBERT column (Table 1).
- Llama-AVSR reports noise only at 433 h with NOISEX, best -5 dB row 16.4 (Table III).
- All quoted target sentences and the GILA, MLCA-AVSR, V-CAFE, AD-AVSR and router-gated quotes match their sources.
- All 8 DOIs match their titles and venues in Crossref. The arXiv ids and the first-version dates match.
- The body before the Appendix is 6,904 characters. No pipeline words appear before the Appendix.
- No earlier result on clean LRS3 at 1,759 h is below 0.68%. The values checked were Whisper-Flamingo 0.76, Llama-AVSR 0.77, MMS-LLaMA 0.72, UASR-LLM 0.69, MTC-AVSR 0.74, Omni-AVSR at 433 h only, and USR at 1.1.

## Findings

1. **major — the review misses a matched result that came out earlier and ties the headline.** Text at fault (Verdict, M06 SOTA line, table M06 cell, verdict.json `standing.today`/`prior_best`, linkedin.txt): "level with the best earlier result, 0.69% from UASR-LLM … today the [concurrent] M2S-AVSR also reaches 0.68%".
   - Evidence: AVUR-LLM (Su, Li, Liu, Ju, Suo, Li, "Robust LLM-based Audio-Visual Speech Recognition with Sparse Modality Alignment and Visual Unit-Guided Refinement", arXiv:2603.03811 v1, 2026-03-04) reports 0.68% clean LRS3 AVSR at 1,759 h (Table 1; text: "Under the 1759 h setting, AVUR-LLM achieves 0.68% WER").
   - Its encoders are the same as DoubleHelix's (Whisper Medium + AV-HuBERT Large, both frozen), and it uses LoRA on LLaMA2-7B.
   - It was public about five months before the target, so it is [concurrent], but it is the closest matched system.
   - At 433 h it reports 0.75%, against DoubleHelix's 0.83% LRS3-only result (Table 1 of the target). So under the 433 h condition DoubleHelix trails a concurrent system with the same encoders by 0.08 points<!--calc-->.
   - AVUR-LLM is in the M06 population (the audit lists arxiv-2603-03811-sparseavsr), yet the review never names it.
   - Fix: add it to the standing sentence, the M06 State-of-the-art line, the table cell, `standing.today` and linkedin.txt. For example: "the [concurrent] AVUR-LLM, with the same Whisper-medium and AV-HuBERT encoders and a 7B LLM, had already reported 0.68% in March 2026 and 0.75% at 433 h, where DoubleHelix reaches 0.83%".
   - The "level with the best" label still stands: 0.68 against 0.69 has no run spread, and the backbones differ. The same labelled hours (1,759, VoxCeleb2 pseudo-labelled by Whisper) and the same clean test condition are confirmed.

2. **major — the second of the three M12 "conclusions fail" is overstated.** Text at fault (M12 section): "Three conclusions fail on the paper's own evaluation. … Second, the 'best average WER' under noise (Sec. 4.3): AVGER's own table gives 1.10% clean, 12.3% at -5 dB and 1.9% at 5 dB…".
   - Evidence: substituting AVGER's own values (1.10, 12.3, 3.7, 1.9) gives an average of 4.75%. Llama-AVSR's own 433 h NOISEX row (0.9, 2.3, 4.2, 16.4) gives about 5.95%. DoubleHelix's 4.3% is still the lowest in both cases<!--calc-->.
   - DoubleHelix also still leads at clean, -5 dB and 5 dB against AVGER's real values. The wrong rows therefore misstate the margins but do not reverse the "best average" ranking.
   - The conclusion is undone only because the protocols are not matched. AVGER trains on a re-split 270 h LRS3 set and draws babble from Snyder et al. 2015 (MUSAN). Llama-AVSR uses NOISEX babble at 433 h. DoubleHelix names no babble source.
   - Fix: reword along these lines: "the 'best average WER' (Sec. 4.3) is unsupported as a comparison. The AVGER and Llama-AVSR rows differ from their sources (…), and the three systems differ in training data and babble source. With the sources' own numbers DoubleHelix still ranks first, but by margins the paper misreports."
   - Alternatively, drop it from the list and say "two conclusions fail". In that case the M12 section must still name the conclusions it undoes; isolation (Sec. 4.2) and the ablation claim do qualify.

3. **minor — the count of repeated-exchange designs misses one the target itself cites, and the denominator is inconsistent.** Text at fault (M06): "among 231 earlier AVSR decoders, 4 designs exchange information repeatedly and 3 repair audio features from video". The table cell gives "repeated exchange in 4".
   - Evidence: DCIM-AVSR (arXiv:2409.00481, target ref [28], which the target calls "single-pass processing", Sec. 1) stacks N Dual Conformer Interaction Modules. Each one passes adapter outputs between the audio and visual streams in both directions ("(x_v^{i+1}, x_a^{i+1}) = F^i(x_v^i, x_a^i), i = 1…N", Sec. II-B). That is repeated cross-modal exchange under the review's own inclusion rule, and it is a second counterexample from the target's own reference list.
   - Whisper-Flamingo's gated cross-attention in every decoder block (one direction) also falls under "cross-attention at several depths".
   - The classification covered the 181 earlier decoders with source text, not all 231 (Appendix).
   - Fix: count at least 5 designs, name DCIM-AVSR next to GILA as contradicting the paper's own "single-pass" description, and write "among 181 earlier AVSR decoders with source text (231 in all)". Update the table cell and the Appendix.

4. **minor — "contradict" claims more than the ablation can show.** Text at fault (Verdict): "its gate ablations contradict the reported gate (Table 3)". The M12 section and linkedin.txt say the same.
   - Evidence: each ablation row is a separately trained model. An always-enhance model is trained with repair on clean and mild inputs too, so it can differ from the full model at -5 dB even when w_repair ≈ 1.0.
   - The no-enhancement against no-HelixReplication pair is stronger. With w_repair = 0, Eq. 16 gives X_final = X_helix in both, yet the rows read 12.4 against 11.8.
   - Fix: "its gate ablations are hard to reconcile with the reported gate". Lead with the identical-computation pair, and word the w_repair ≈ 1.0 point as an inference that the result differs only through training.

5. **minor — "only at -5 dB" is ambiguous.** Text at fault (M06): "three turns beat one only at -5 dB, 11.6% against 12.8% (Table 3)".
   - Evidence: the K ablation is reported only at -5 dB (Sec. 4.4, Table 4). The sentence can be read as saying that K = 3 fails to beat K = 1 at other SNRs, which the paper never tests.
   - Fix: "the turn count is tested only at -5 dB, where three turns give 11.6% against 12.8% for one".

6. **minor — the M12 State-of-the-art cell understates M2S-AVSR's protocol.** Text at fault: "[[4]] names the babble dataset of every compared system".
   - Evidence: the M2S-AVSR Table III caption also says "The results of all methods are reproduced using the official open-source implementations". The authors add that noisy results "may not be strictly comparable due to differences in babble-noise generation protocols" (Sec. V-A).
   - Re-running the comparators is exactly the control DoubleHelix lacks.
   - Fix: "[[4]] re-runs every compared system from official code and names each babble source [concurrent]". Credit the comparability caveat to its authors.

7. **minor — the dating boundary is loose.** Text at fault (Appendix): "prior before 2026-01, [concurrent] 2026-01 to 2027-01".
   - Evidence: the target's v1 is 2026-07-31, so the ±6-month window runs from 2026-01-31 to 2027-01-31. No listed item changes label, so the impact is cosmetic.
   - Fix: state the window as 2026-01-31 to 2027-01-31.

8. **minor — linkedin.txt repeats findings 1, 2 and 4.**
   - Text at fault: "At publication this was level with the best earlier result, 0.69% from UASR-LLM" (AVUR-LLM is missing). "The noisy comparator rows differ from the source papers" is fine as written. "the gate ablations contradict the gate behaviour the paper reports" has the wording of finding 4.
   - Fix: add the concurrent AVUR-LLM 0.68% (same encoders) and change "contradict" to "are hard to reconcile with".
   - Otherwise linkedin.txt matches the review: same numbers, no slot codes and no pipeline words.

Count: 8 findings (2 major, 6 minor).

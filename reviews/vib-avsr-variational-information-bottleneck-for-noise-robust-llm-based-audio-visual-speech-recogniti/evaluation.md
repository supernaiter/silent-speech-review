Evaluator: a language model separate from the writer

# Evaluation: VIB-AVSR review (arxiv-2606-29632-vibavsr)

Sources checked: target text (arXiv:2606.29632 v1, wiki `papers/arxiv-2606-29632-vibavsr/source/text.txt`, Tables 1-4, Sec. 1-5, reference list); Llama-MTSK (`arxiv-2503.06362`, Sec. III-A, Table II); MoME (`arxiv-2510.04136`, Table 1, Table 2, Appendix A.3, Table 6); Omni-AVSR (`arxiv-2511.07253`, Sec. III-A, Table I); CAV2vec (`arxiv-2504.18539`, Sec. 2); Crossref for the 7 DOIs; arXiv API for the 9 arXiv ids. Gate rerun: check_review.py 0 FAIL, 1 WARN (read budget), body 6,878 characters.

## Findings

1. **Major — standing: the 2.1% comparator is not the best earlier result on that task, and it is a later one-time number that MoME already beat.**
   Text at fault: Verdict sentence 1, "above the 2.1% Llama-MTSK reported fifteen months earlier with the same 223 labelled hours and an 8B LLM [2], still the reference for that condition"; `verdict.json` `standing.prior_best` and `standing.today` "2.1% [@cappellazzo2025mtsk]"; `short` "(2.38% against 2.1% earlier)"; ref 2 note "best earlier LRS2 result with LRS2-only training"; M06 table cell.
   Evidence: MoME (arXiv:2510.04136 v1, 5 Oct 2025, prior: 9 months before the target), Appendix Table 6, "All methods use Whisper medium as audio encoder and Llama 3.1-8B as LLM": MoME-23/4-MHSA 1.9% at (4,2) and 1.8% at (4,5); MoME-23/4-LAYER 1.9% at (4,2). The same table reprints Llama-MTSK MS at 2.1%. Training is LRS2 only with NOISEX babble augmentation (App. A.3), the same regime as Llama-MTSK. MoME is already cited as [10] and was read, but only its Table 2 (noise) was used.
   Fix: prior_best and today = 1.8% LRS2 clean AVSR, Whisper-medium + Llama 3.1-8B, LRS2-only, noise-augmented training [@cappellazzo2025mome] (Table 6). Rewrite the first Verdict sentence, `short`, `standing`, ref 2 note and the M06 cell accordingly. at_publication stays "below the best" against any-scale results, but see 2.

2. **Major — the 2.1% vs 2.38% comparison is not the same training condition; the matched-scale comparator was missed, and against it the paper is level.**
   Text at fault: Verdict sentence 1 and `standing.basis` ("Llama-MTSK with an 8B LLM and the same LRS2 training data reports 2.1%; VIB-AVSR uses a 1B LLM ...").
   Evidence: Task and data match (LRS2 test, noise-free AVSR, 223 h LRS2 training). Training does not: Llama-MTSK's 2.1% uses Llama 3.1-8B, audio/video rates (4,2), NOISEX babble training, beam 15 (Sec. III-A, III-B, Table II); VIB-AVSR uses Llama 3.2-1B, rates (3,3), MUSAN noise training, decoding unstated (Sec. 4.1). An 8x LLM gap is a design condition that decides the result on LRS2 (Llama-MTSK Sec. III-B: "The smaller size of the LRS2 dataset necessitates the larger LLM"). The matched prior exists: Omni-AVSR (arXiv:2511.07253 v1, 10 Nov 2025, prior) uses the target's exact backbone (Whisper medium, AV-HuBERT Large, Llama 3.2-1B, LoRA rank 64; Sec. III-A) and reports LRS2 AVSR Llama-AVSR 2.5/2.6, Llama-MTSK 2.5/2.5, Llama-MT 2.5/2.4 at (4,2)/(4,5) (Table I). Against this 1B line VIB-AVSR's 2.38% (noisy training) and 2.42% (clean training) are level with the best (2.4%), not below it. Omni-AVSR is in the review's own population (M06 audit) and is not cited.
   Fix: state both: below the any-scale best (1.8%, 8B, MoME) and level with the best 1B result (2.4%, Llama-MT in [Omni-AVSR], same encoders and LLM); name LLM size, token rates and training-noise corpus as the conditions that differ. Add Omni-AVSR as a prior reference. Also correct the LinkedIn text (finding 9).

3. **Minor — M06 state-of-the-art cell is a system-level clean result, not this component's condition, and contradicts the section's own SOTA line.**
   Text at fault: M06 row, "[[2]] 2.1% clean LRS2, LRS2-only training, against 2.38%"; the M06 section's **State of the art** line instead uses MoME noisy LRS2 numbers.
   Evidence: rule 4 of the checklist (SOTA cells only for the same task and condition). The component is a noise regulariser; the section itself treats LRS2-under-babble as its condition.
   Fix: put the MoME Table 2 noisy-LRS2 line (with "noise corpus, LLM and rates differ") in the cell, or "–"; move the clean standing to the Verdict only.

4. **Minor — M12 section does not name the conclusion it undoes inside the section.**
   Text at fault: M12 section ending "the per-SNR conclusions of Sec. 4.2 and Sec. 5 rest on differences the paper's two reports do not resolve."
   Evidence: The concrete conclusion (speech noise: "VIB-AVSR still reduces WER across all SNR conditions except 5 dB", Sec. 4.2) is named only in the Verdict. The arithmetic is correct: Table 1 vs Table 2 (4,8) differ by 0.62, 1.02, 0.61, 0.40, 0.03 points; speech-noise gains are 0.14, 1.71, 0.24, 0.13 at −10, −5, −2, 0 dB; five-SNR means 17.39 vs 17.36<!--calc-->; largest babble gain moves from −2 dB (2.46) to −5 dB (2.94). So the section does undo a named claim, which justifies it under the M12 rule, but it must say so where it stands. Sec. 5 claims "consistent WER reductions ... across SNR levels"; under clean training the babble gains at 0 and 5 dB (0.06, 0.19) are also inside the 0.40-1.02 disagreement and could be added.
   Fix: end the M12 section with: "This undoes the claim that VIB-AVSR 'still reduces WER across all SNR conditions except 5 dB' under speech noise (Sec. 4.2), which survives only at −5 dB, and the 'consistent' per-SNR reductions of Sec. 5 at 0 and 5 dB."

5. **Minor — the disagreement is more likely a test-mixture draw than a training run, and the review's wording ("runs", "no repeated runs") should reflect that.**
   Text at fault: Question "Which runs produced Table 1 and Tables 2-4"; Verdict "a baseline with no repeated runs".
   Evidence: Both tables give exactly 2.38% at ∞ for the configuration while every noisy cell differs (Tables 1, 2), which points to the same checkpoint scored on different MUSAN mixtures. That still makes it evaluation spread, and it also means the baseline comparison in Table 1 is meaningful only if both models were scored on the same mixture draw, which the paper does not state.
   Fix: write "the identical noise-free value suggests the same model scored on different noise mixtures<!--calc-->"; add a question whether Llama-AVSR and VIB-AVSR in Table 1 share the same mixed test files.

6. **Minor — M06 encoder-output comparison is confounded by β and interpolation.**
   Text at fault: "that variant already yields 1.13 of the 1.30 points" (M06 section); "reaches 15.03% against 14.86% for the chosen layers" (Verdict).
   Evidence: Sec. 4.3: the −1 placement uses the projector as the VIB with β = 10^-7 following [33] and no interpolation ("we don't do the interpolation in this case"); the in-LLM rows use β = 0.1/H and α = 0.5. The arithmetic (16.16 baseline over six babble columns<!--calc-->) is right.
   Fix: add "with a different β and no interpolation (Sec. 4.3)" so the reader sees the comparison is not matched on the regulariser.

7. **Minor — author name in ref 9.**
   Text at fault: "Anand, Cappellazzo, U., ..."
   Evidence: the target's own reference [18] gives "A. Anand"; arXiv lists the mononym "Anand". Acceptable as is; if a given name is known, use it consistently with the .bib.
   Fix: optional; keep as arXiv gives it, but make the .bib match.

8. **Minor — "fifteen months earlier" relies on Llama-MTSK v1 (Mar 2025); the read version is v2 (Aug 2025).**
   Text at fault: Verdict sentence 1.
   Evidence: wiki text is arXiv:2503.06362v2 (6 Aug 2025); whether v1 carried the 2.1% Table II row was not shown. Moot once finding 1 replaces the comparator with MoME (Oct 2025, v1), but if Llama-MTSK stays, date it from the version whose number is quoted.
   Fix: drop the interval or date it from the cited version.

9. **Major (linked to 1-2) — LinkedIn text repeats the wrong standing.**
   Text at fault: linkedin.txt, "above the 2.1% Llama-MTSK reported in 2025 with the same data and a larger LLM."
   Evidence: findings 1-2. Other LinkedIn statements check out: 0.17 points (15.03 − 14.86), "up to 1.02 points, more than most speech-noise gains" (3 of 4 gains below 1.02), 1.46 and 1.98 points.
   Fix: "on clean LRS2 with LRS2-only training it reaches 2.38% WER, level with the best earlier result using the same 1B LLM (2.4%) and above the best with an 8B LLM (1.8%, MoME, 2025)."

## Items checked and found correct

- All Table 1-4 values quoted; 11 placements spanning 14.86-15.77; quotes "no placement offering a consistent advantage", "across all SNR conditions except 5 dB", "a mechanism distinct from data augmentation", "comparable"; clean ∞ 2.34→2.42 and 2.72→2.38.
- MoME Table 2 noisy LRS2 figures (11.8/41.8 vs 9.6/32.6) and its NOISEX-at-inference description.
- Chronology: MVIB-Lip (Oct 2025) prior; UBG-Net (Jul 2026) [concurrent]; window 2025-12 to 2026-12 correct.
- All 7 DOIs and 9 arXiv ids match their titles, venues and years (Sheng et al. TMM 25:6563-6574, 2023; target Interspeech 2026 pp. 7501-7505).
- CAV2vec's "information bottleneck structure" refers to Mai et al. 2023 (multimodal sentiment) and UniVPM, not an AVSR IB regulariser; the 0-of-227 design count is not contradicted by the wiki texts that mention information bottleneck together with AVSR or lip reading.
- No banned or pipeline vocabulary before the Appendix or in the JSON; `short` has no slot codes; body 6,878 characters by the gate.

Count: 9 findings (3 major: 1, 2, 9; 6 minor).

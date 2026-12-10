Evaluator: a language model separate from the writer

# Evaluation: Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding

Sources checked: arXiv 2507.02800 v1 (work-aux v1/text.txt) and v2 (wiki papers/arxiv-2507.02800/source/text.txt); Willett et al. 2024 lessons (2412.17227); Li et al. DCoND (2411.10657); BIT (2511.21740 v5); LightBeam (2603.14002); CORP (2311.03611); MAS-BIT notes in the published review; Crossref for all 10 DOIs; arXiv API for all 9 arXiv ids. check_review.py, run read-only: 0 FAIL, 1 WARN (read budget), body 6,815 characters.

## Findings

1. **Major: the standing "below the best" ignores run spread, the authors' own test and the concurrent citation.**
   Text: "behind the 8.00% of the best earlier single model, a bidirectional GRU [[2]]" (Verdict); `standing.at_publication: "below the best"`.
   Evidence: 8.54 is a 10-seed mean (SEM 0.11, so seed SD about 0.35); 8.00 is one run (v2 Table 1 caption: "Linderman Lab GRU (N= 1)"). The gap of 0.54 is about 1.5 seed SDs. The review uses SEM arithmetic to credit its own 2.58-point lead but does not apply it here. The authors test this comparison themselves (v2 Sec. 4.2): "there was no significant difference in performance between either the time-masked Transformer (N= 10 seeds) and the Linderman Lab GRU (N= 1 seed) (p>0.05; one-sample t-test) or the time-masked Transformer and the diphone decoding approach (N= 5 seeds)". The [concurrent] BIT (Sec. 5.1) credits the target with "the previous best of 7.98%" for non-ensembled models, which is below 8.00%. The review asks the authors about the 7.98% but does not let it affect the standing.
   Fix: change `at_publication` to "level with the best" (within seed spread of the 8.00% one-run bidirectional model). Alternatively keep "below the best", but write in the same sentence that the comparison is a 10-seed mean against one run, credit the authors' non-significant test (v2 Sec. 4.2), and note that BIT lists the target at 7.98%. Also name DCoND-L at 8.06% (Li et al. Table 1) as the second earlier bidirectional single model.

2. **Major: the M03 state-of-the-art cell (8.36%) is worse than the target's own result under the same decoder.**
   Text: "**State of the art:** causal single model, 8.36% with the benchmark decoder, the same group's [later] masked Transformer (2026) [[5]]"; slots M03 `sota: "8.36% causal single model"`.
   Evidence: LightBeam Table 2 gives "WFST-Based 8.36±.12" for the causal time-masked Transformer with a *bounded KV cache*. The WFST decoder in LightBeam Sec. 3.3 is the same 5-gram plus OPT 6.7B rescoring. The target v2 Table 1 gives 8.18±0.22 with that decoder. So 8.36% is not the best value under the benchmark decoder, and its encoder condition (bounded KV cache) differs. The only causal value below 8.18% is LightBeam's 8.08%, and it uses a different decoder. The Verdict's "the best causal one 8.08% [[5]]" does not name that decoder change.
   Fix: in M03 use "8.08% causal, LightBeam decoder [[5]]; with the benchmark decoder no later causal single model is below the target's v2 8.18%". Otherwise write "–". In the Verdict write "the best causal one 8.08% with a different CTC decoder [[5]]".

3. **Major: the DietCORP position is internally inconsistent and its comparison with CORP is not like-for-like.**
   Text: Verdict "DietCORP is a cheaper CORP [[6]]"; M03 "DietCORP is weaker."; "over days 7 to 30 after training (Fig. 2A) against CORP's 403 days online"; claims bullet "The cost advantage over CORP is argued ..., not measured".
   Evidence: the Verdict asserts "cheaper" as fact, while the review's own claims section says the cost was never measured. v1 Sec. 5.4 only "expect[s]" it to be several-fold; v2 Sec. 3.7 argues it. "DietCORP is weaker" reads as a performance judgment, but no matched comparison exists. CORP's 93.84% is character accuracy in online handwriting over 15 monthly sessions (CORP Abstract). DietCORP is scored in offline speech-WER replay. Different task, metric and online status, so "against CORP's 403 days" is not a matched comparison. The table's M03 state-of-the-art cell handles this correctly by leaving CORP out.
   Fix: in the Verdict write "DietCORP is argued to be cheaper than CORP [[6]] (Sec. 3.7) but is tested only against no adaptation, offline, on one participant". In M03 replace "DietCORP is weaker." with "The evidence for DietCORP is thinner." Present the 403-day figure as a difference in evidence (online, handwriting, characters) and not as a yardstick.

4. **Major: the "real-time" criticism targets a claim the paper does not make and presents the authors' own caveats as the review's finding.**
   Text: Verdict "'Real-time' overreaches: the headline needs a sentence-level OPT 6.7B pass, and the pseudo-labels a 3-gram model of about 60 GB (Sec. 5)"; claims bullet 1.
   Evidence: the abstract attaches "in a real-time decoding setting" to "mitigate performance degradations across held-out days". Those results use the 3-gram LM (v2 Fig. 2 caption, Sec. 4.3), not the 5-gram plus OPT headline. The authors themselves call the 5-gram setup offline: "The offline setup is better optimized, yet also substantially increased latency and memory requirements" (v1 Sec. 5.2). They name the target as "streaming compatible" (v2 Sec. 4.1). They concede the 60 GB 3-gram (v2 Sec. 5, v1 Sec. 6) and beam revision (v2 Sec. 5). They also list greedy or "real-time audio decoding"-compatible systems as future work (v1 Sec. 6). The valid points are: (a) no closed-loop or online run exists, and (b) the pseudo-label loop needs the 60 GB 3-gram, which the authors themselves concede.
   Fix: in the Verdict write "The 'real-time' wording in the abstract rests on offline replay: no result is closed-loop, and DietCORP's pseudo-labels need the 3-gram LM that the authors concede takes about 60 GB (Sec. 5)." Remove the OPT-headline clause, or credit it as the authors' own label (v1 Sec. 5.2).

5. **Minor: the SEM arithmetic is loose.**
   Text: "The 2.58-point lead over 11.12% is about 20 times the SEMs of 0.11 and 0.13<!--calc-->".
   Evidence: 2.58/0.11 = 23.5 and 2.58/0.13 = 19.8. The standard error of the difference is sqrt(0.11² + 0.13²) = 0.17, which gives about 15 times. The authors' own test (v1 Sec. 5.2: "significant (p< 0.001)") goes uncredited.
   Fix: "about 15 times the standard error of the difference<!--calc-->; the authors report p < 0.001 (v1 Sec. 5.2)".

6. **Minor: the training-set size is wrong for the version cited.**
   Text: "Both sides train on the same 8,800 sentences. On the 3-gram test set (v1), ..."
   Evidence: v1 Sec. 4.1 has "8,770 sentences in train"; v2 Sec. 3.3 has 8800.
   Fix: "8,770 sentences (v1; 8,800 in v2)", or drop the number.

7. **Minor: the authors' own attribution and controls are presented as the review's.**
   Text: "Longer training does not explain it: the unmasked Transformer, trained as long, reaches 20.17% ..."; "The gain comes from training-time masking (M03)".
   Evidence: v2 Sec. 4.4: "this indicates that the performance benefits ... cannot be attributed to extended training time alone" and "time-masking is a generally useful augmentation for neural speech decoding across network architectures". Also, v1 Sec. 6 gives masked training as 73→600 epochs, while v2 gives 250. This version difference bears on the "trained as long" argument and is not raised.
   Fix: "The authors rule out longer training (Sec. 4.4: ...)". Add the 600 against 250 epochs difference to the version question.

8. **Minor: the seed count and the comparison wording are wrong for the Table 4 contrast.**
   Text: "the Transformer gains 17.15% against 17.85% validation WER over 4 seeds (Table 4)".
   Evidence: Table 4 caption: "10 seeds were run for the original model, and 4 seeds were run for the ablations". The authors describe the gap as the GRU "only performed 4% worse", and the v1 test difference was non-significant.
   Fix: "17.15% (10 seeds) against 17.85% (4 seeds), validation, no test reported".

9. **Minor: the held-out-day numbers are from v2 but are not labelled.**
   Text: "WER rises from 22.74% to 32.58% without it and from 21.24% to 22.97% with it (Fig. 2A, 4 seeds)".
   Evidence: these are v2 Sec. 4.3 figures. v1 Sec. 5.4 / Fig. 4A give 23.89%→32.28% and 22.91–23.98%. The review labels v1 and v2 everywhere else.
   Fix: add "(v2)".

10. **Minor: the recalibration count is overstated.**
    Text: "Across days, 29 of 37 earlier online implanted BCIs recalibrate with supervised data (Appendix)".
    Evidence: the Appendix category is "supervised per session or not stated 29" at the keyword-match tier.
    Fix: "29 of 37 ... use supervised recalibration or describe no other scheme (Appendix)".

11. **Minor: the conditions of the "today" result are not named.**
    Text: "today the best single model is the [concurrent] BIT at 6.35% [[3]]".
    Evidence: BIT Cascaded is a non-causal Transformer encoder pretrained on other recordings ("367 hours of intracranial data", per [[5]]). Its result also depends on fine-tune data (BIT App., 6.35% with and 7.24% without). The rules require extra data and causality to be named on state-of-the-art lines.
    Fix: "the [concurrent] BIT at 6.35%, a bidirectional encoder pretrained on other recordings [[3]]".

12. **Minor: the M07 state-of-the-art cell omits its conditions.**
    Text: "5.01% '24, merged 10 seeds [[5]]".
    Evidence: per LightBeam Sec. 4.2, this is a *noncausal* time-masked Transformer with the LightBeam decoder and Llama 3.1 8B correction. The target's 5.68% is causal.
    Fix: "5.01% '24, noncausal encoder, LightBeam decoder, 10-seed merger [[5]]".

13. **Minor: the inclusion rule contradicts the population it describes.**
    Text: Appendix M03/M06: "reviews, competition descriptions, ... excluded"; the population includes [[2]] "Brain-to-Text Benchmark '24: Lessons learned".
    Evidence: [[2]] is the organisers' competition description. It counts as a prior only through its own 8.00% model.
    Fix: "competition descriptions excluded except for decoders they train and score themselves (the organisers' 8.00% model [[2]])".

14. **Minor: next step 3 has been partly done by a work the review cites.**
    Text: "3. M03: time masking on a second participant's data, the authors' own caveat (Sec. 5)."
    Evidence: LightBeam Table 2 ([[5]], [later], same group) runs the causal time-masked Transformer on Brain-to-Text '25 (a second participant): 4.95% / 4.81% with the WFST decoder. It has no unmasked control.
    Fix: "3. M03: an unmasked control on a second participant; [[5]] reports the masked Transformer on Brain-to-Text '25 without one."

15. **Minor: the 7.98% question is fair but disconnected from the standing.**
    Text: "BIT [[3]] cites this paper at 7.98%; which run is that?"
    Evidence: 7.98% matches neither 8.54% (v1) nor 8.18% (v2). It is a fair question for the authors, since it is attributed to them. If it is a submitted single run, it is below 8.00%, which bears on finding 1.
    Fix: keep the question and add "if it is one submitted run, the target was level with or ahead of the 8.00% one-run entry".

16. **Minor: an M12-style point that undoes no conclusion.**
    Text: "held-out-day results have 4 seeds and no significance test (Fig. 2)".
    Evidence: the DietCORP gap on day five (32.58% against 22.97%) is about 10 points, while SEMs are at most 0.72. Four seeds do not undo the conclusion (rule 10).
    Fix: delete the clause, or keep it only in the M12 table note.

17. **Minor: the Appendix wording conflicts with the writer lessons.**
    Text: "Ledger counts: 1,526 slot-filled ...; 14 pattern match (unique studies)" (three times).
    Evidence: the writer lessons ban "ledger" in any published text and reserve "pattern match" for the rendered matched_tier label ("use 'keyword matches'"). review-format.md allows ledger counts in the Appendix, so this follows the lessons over the older format.
    Fix: "Counts: 1,526 slot-filled; 14 keyword matches (unique studies)".

18. **Minor: the causal baseline is misattributed to the benchmark.**
    Text: "2.58 points under the benchmark's causal GRU over the same 10 seeds" (Verdict); "the benchmark causal GRU retrained" (`standing.basis`).
    Evidence: the benchmark's baseline is bidirectional (9.7%, [[2]]; v1 Sec. 5.2 "bidirectional baseline GRU reported in Willett et al."). The 11.12% unidirectional GRU is the authors' own retrain (v2 Table 1 "Baseline Unidirectional GRU").
    Fix: "2.58 points under the authors' causal retrain of the benchmark GRU (11.12%, same 10 seeds)".

## Checked and found correct

- v1 8.54±0.11 and v2 8.18±0.22; 12.9M (v1 Table 1) against 9.4M (v2 Table 2); 56.7M, 2.66 against 5.55 GiB (v2); 1.33 GiB (v2 Table 3).
- 15.25→15.20→12.46→12.27 (v1 Sec. 5/5.1). 2.74 of 2.98 and 2.58 are correct and marked `<!--calc-->`.
- 17.15 / 17.85 / 20.17 (v2 Table 4); 11.12±0.13; 12.17 (v2 Table 1); 53.44% (App. J); 60 GB (v2 Sec. 5).
- Top 100 beams, unpruned 5-gram and OPT 6.7B (App. E); logit time excluded (App. H); "Real-time" abstract quote; z-scoring per 20-50-sentence block.
- 8.00% (Willett 2024 Sec. 2.3); 39.58 against 16.63 PER (Li et al. Table 6, Transformer against GRU); "they did not seem to improve performance here" ([[2]] Sec. 6); CORP 403 days at 93.84%; LightBeam 8.08 / 8.36 / 5.01; BIT 6.35 / 7.98; MAS-BIT 7.877 (reproduced BIT cascade).
- Labels: BIT first public 2025-11-21, four months after the target's 2025-07-03, so [concurrent] is correct. LightBeam (2026-03) and MAS-BIT (2026-11) are [later]. No [concurrent] or [later] work is counted as prior.
- M06 "first Transformer encoder to match the GRU": supported. No Transformer decoder scored on the Brain-to-Text '24 holdout appears among the 25 collection papers that name the benchmark before 2025-07. [[2]] reports that entrants' Transformers gave no benefit, and [[10]] dropped its Transformer.
- M03 ahead by result on the causal condition: supported, with the caveats in findings 5, 7 and 18.
- Citations: all 10 DOIs resolve to the stated titles, venues, pages and authors, including 10.52202/085713-3112 (NeurIPS 38, 103247-103272) and 10.52202/075280-1831 (NeurIPS 36, 42258-42270). All 9 arXiv ids match their titles.
- Format: English only. No banned or pipeline words before the Appendix. Body 6,815 characters (gate count). `short` has no slot codes. No M12 section.

Count: 18 findings (4 major, 14 minor).

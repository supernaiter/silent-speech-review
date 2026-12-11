Evaluator: a language model separate from the writer

# Evaluation: EEG-PRIME (arXiv 2608.13072)

Sources: target v1 (wiki arxiv-2608.13072, first public 2026-08-13 per arXiv listing); LEAF v2 (wiki arxiv-2509.24302), plus LEAF v1 (2025-09-29, then titled "ELASTIQ: EEG-Language Alignment with Semantic Task Instruction and Querying") and v3 (2026-10-31) from arXiv; NeuroTTT, Jeong 2022 and Khanday 2026 (arxiv-2607.27268) from the wiki; arXiv API and Crossref for citations. Gate re-run: check_review 0 FAIL, 1 WARN (read budget), body 6,790 characters.

Verified correct: 0.4769/0.3461, TSception 0.5314, LaBraM 0.4819, LEAF 0.5453/0.4317 (three seeds), 20.79 M parameters, Chisco and ThinkOutLoud in pretraining, Table IV values 0.6465/0.6142/0.6165, no adversary ablation, Fig. 9(h)/Sec. VI-C direct inference only, 47 references with no LEAF/ELASTIQ citation, NeuroLM as named precedent (Sec. II), seven shared authors, all calc lines (6.84 points, 12.5% relative, 5.45 points, chance 0.20), standing "below the best", `short` without slot codes, DOIs of [1]–[5].

## Findings

1. **major — the prior label for LEAF's 0.5453 rests on a version inside the concurrent window.**
   Text: reference [2] and the .bib note "BCIC-Speech result on the same split (values from v2, 2026-03)"; `verification_status.open_items` "LEAF values are from its v2 (2026-03); v1 (2025-09) BCIC-Speech values were not compared."
   Evidence: LEAF v2 is dated 2026-03-23, 4.7 months before EEG-PRIME v1 (2026-08-13), so a value taken from v2 is concurrent, not prior. I checked v1 (arXiv 2509.24302v1, 2025-09-29, titled ELASTIQ). Its main results table already gives BCIC-Speech B-Acc 0.5453 and Kappa 0.4317 (identical), and its text says "achieves the state-of-the-art performance (54.53%) on this covert speech dataset". So the standing "below the best prior" holds. One difference: v1 describes the split as "First 300 trials train, remaining trials test (validation drawn from training set)", while v2 uses train 1–250, validation 251–300 and test 301–350. The test trials are the same, but the training trials differ. v1 baselines also differ: TSception 0.5360, LaBraM 0.4822. v3 (2026-10-31, later) keeps 0.5453 (Kappa 0.4316), so the "today" claim also holds.
   Fix: anchor the prior on v1. In [2] and the .bib, replace "(values from v2, 2026-03)" with "BCIC-Speech 0.5453 balanced accuracy from v1 (2025-09, then titled ELASTIQ), unchanged in v2 (2026-03) and v3; same test trials 301–350". In the Verdict and standing.basis, write "reported in 2025-09" and change "identical split" to "the same test trials". Also say that LEAF v1 trained on trials 1–300, so only v2 matches the training split exactly. Delete the open item.

2. **major — open items leak into the published JSON.**
   Text: `<slug>.json` and `extra.json` `verification_status.open_items`. One item says "…v1 (2025-09) BCIC-Speech values were not compared." The other says "…is an inference from trial counts, not stated by either paper."
   Evidence: both are process notes. "were not compared" is exactly the kind of excuse wording that review-format rule 3 bans. They also land in the published row.
   Fix: remove `open_items`. The first item is resolved by finding 1. For the second, Jeong 2022 states "Seventy trials per class (70× 5 = 350 trials) are released for training (60 trials per class) and validation (10 trials per class)… The test data were released as 10 trials per class." That supports the question already in "Questions for the authors". Keep it only there, with no note in the JSON.

3. **minor — the baseline overlap with LEAF is understated, and one premise is not in the paper.**
   Text: "Every BCIC-Speech baseline mean in Table II(d) equals LEAF's … as does EEGNet on OpenBMI-MI … Retrained baselines (§IV-B) rarely reproduce three-seed means to four decimals."
   Evidence: the four-decimal match is correct. But it is not limited to BCIC-Speech plus one EEGNet cell. Across Table II, 240 of the 256 baseline mean values (balanced accuracy and Kappa, 8 baselines × 16 datasets × 2 metrics)<!--calc--> equal LEAF v2 Table III. That covers every dataset the two papers share. The 16 that differ are the ADHD column, which LEAF v2 does not report (it has OpenBMI-SSVEP there). The standard deviations coincide in only 3 of 256. The means match v2 (2026-03), not v1 (v1 BCIC-Speech: TSception 0.5360, LaBraM 0.4822). Separately, §IV-B says only "we selected … baselines" and never says they were retrained. "Retrained baselines (§IV-B)" attributes a claim the paper does not make.
   Fix: "All baseline means on the 15 datasets shared with LEAF (240 of 256 values in Table II) equal LEAF's March 2026 tables to four decimals, while only 3 of 256 standard deviations agree. §IV-B does not say whether the baselines were rerun." Update the LinkedIn bullet the same way.

4. **minor — "first" in M03 can be read as a field-wide priority claim.**
   Text: "LEAF [[2]](#ref-2) instruction-tunes across datasets first, end to end."
   Evidence: NeuroLM (cited by the target in Sec. II as multi-task instruction tuning across EEG tasks, 2024) did multi-dataset instruction tuning earlier. It falls outside the speech-decoder population only because it has no speech task. "End to end" is correct for LEAF ("conducted in an end-to-end manner").
   Fix: "LEAF [2] first instruction-tunes across datasets (end to end) before per-dataset fine-tuning". Optionally add that NeuroLM did multi-task instruction tuning outside speech.

5. **minor — the M12 state-of-the-art line leaves out a stronger prior number on the same data and gives a contested protocol for 82.6%.**
   Text: "under the competition protocol, 82.6% accuracy on the released test trials [[5]](#ref-5)".
   Evidence: NeuroTTT [3] (2025-09-30, prior) reports 0.5898 balanced accuracy, five classes, on BCIC2020-3 within-subject with "the original competition data splits" (Table 1, TTT with Tent on CBraMod). That beats both LEAF and EEG-PRIME. It uses a different protocol (per-participant models), so the standing is unaffected, but it belongs on the per-participant side of the M12 line. On 82.6%: Jeong 2022 gives it as the competition's best result. The concurrent benchmark Khanday et al. (arXiv 2607.27268) says the best entry reached "82.6% on validation and far lower accuracy on the held-out test set".
   Fix: "under per-participant competition splits, NeuroTTT's 0.5898 balanced accuracy (2025) [3]; the competition's best entry reported 82.6% [5]". Drop "on the released test trials", or cite Khanday [concurrent] for the disagreement.

6. **minor — two internal inconsistencies in the target that bear on M03 and M12 are missed.**
   Evidence: (a) Sec. IV-A says "All datasets use a cross-subject protocol, with 20% of the training subjects further held out for validation". Table I lists BCIC-Speech (and the SEED sets) as CT, a cross-trial split, so the validation rule cannot apply as stated. That bears on the 251–300 question. (b) Implementation details say "with all parameters updated jointly within each stage" and, a few lines later, "The pretrained EEG encoder is frozen". The review's "frozen encoder" rests on the second sentence.
   Fix: add one bullet to "Where the claims outrun the evidence" that quotes both pairs.

7. **minor — process wording in the Appendix.**
   Text: "Known-item recall in this run 0.5 with the table's terms … 0.33 in the table's first run."
   Fix: "Known-item recall 0.5 with the table's terms (missed: LEAF and the target); earlier table value 0.33."

8. **minor — the NeuroTTT title does not match the arXiv listing.**
   Text: [3] "NeuroTTT: Bridging Pretrain-Downstream Task Misalignment…".
   Evidence: the arXiv API title is "NeuroTTT: Bridging Pretraining-Downstream Task Misalignment in EEG Foundation Models via Test-Time Training". The PDF header reads "PRETRAIN–DOWNSTREAM".
   Fix: use the arXiv listing title in refs.json and the .bib.

LinkedIn check: linkedin.txt agrees with the review (0.4769; LEAF 0.5453; TSception 0.5314 and LaBraM 0.4819 ahead; LEAF not cited; no adversary ablation; four-decimal match with different spreads; abstract's "consistent improvements" fail for covert speech; competition-protocol next step). It has no open items. After fixes 1 and 3, change "the same group's earlier LEAF reported 0.5453" to "LEAF reported 0.5453 in September 2025". Widen the baseline bullet to "all baseline means on the 15 datasets shared with LEAF". If fix 5 is applied, drop any implication that 82.6% is a test-set figure (the current LinkedIn text does not state it).

Count: 8 findings (2 major, 6 minor).

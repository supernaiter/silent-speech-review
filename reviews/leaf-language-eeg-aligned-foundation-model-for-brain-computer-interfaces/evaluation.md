Evaluator: a language model separate from the writer

# Evaluation: LEAF (arXiv 2509.24302)

Sources checked: the read-only wiki copy of the paper (v2, sha256 c809d7b0…), the writer's v1 and v3 copies and the NeuroLM v1 copy (work-aux), and the wiki copies of the comparator papers (Lee 2020, the 2020 competition review, Alharbi 2024, NeuroTTT, EEG-PRIME, Lamprou 2025). Also read: CBraMod arXiv 2412.07236v1 (first public 2024-12-10, Appendix E.3, Table 9), and CSBrain arXiv 2506.23075 (first public 2025-06-29, Table 2), plus arXiv and Crossref records for every reference.

## Quotes and numbers checked (all pass)

I checked all 13 quotes the writer took from v1, v3 and NeuroLM against the copies, along with the v2 quotes:
- v1: "state-of-the-art performance (54.53%) on this covert speech dataset" (Sec. 3.3); the Table 1 BCIC-Speech row (0.5360 TSception, 0.4288 CBraMod, 0.5453 LEAF; kappa 0.4317); Table 11 "First 300 trials train…"; the Sec. 3.6 sentence; the 29 Sep 2025 stamp; Table 2 leaving out BCIC-Speech.
- v3: Sec. 2.4 "The IQF and textual class prototypes are excluded…" and "attach a randomly initialized, dataset-specific multilayer perceptron"; Table 7 (0.5453±0.0023 MLP, 0.5338±0.0078 Q-Former); Table 3 TSception 0.5314; Appendix E.1 ("not yet systematically probed…" and "uses a learned classification head with a fixed output label set").
- NeuroLM: "first to introduce instruction tuning…" and "enlarge the text vocabulary with the learned EEG codebook".
- v2:
  - The abstract has "serve as semantic priors" and Sec. III-C has "does not introduce any additional classification head".
  - Fig. 3: 0.20 is the 15th of 16 bars, which is BCIC-Speech in the axis order, in all three conditions.
  - Fig. 6D gives 0.4738 and 0.5004; Sec. IV-A gives 1153 h; Sec. IV-B gives 26.42 M.
- Comparators: 59.47, 82.6%, 77.8%, 0.5898 and 0.4769 all match their sources.
- The <!--calc--> values check out: 0.93 points, 4.94 points, and 1/5 chance.
- Chronology labels are correct. NeuroTTT (2025-09-30) is concurrent and EEG-PRIME (2026-08-13) is later.

## Findings

1. **Major: the standing misses the closest prior pooled result, and the "no shared measure" framing rests on a false absence.**
   - Text at fault: "on a split no earlier study used" (Verdict). Also `standing.prior_best: null`, `at_publication: "no shared measure"`, and in M12 "none pools participants on a cross-trial split, as LEAF does".
   - Evidence, CBraMod (Wang et al., arXiv 2412.07236, 2024-12-10, prior; the target cites it as ref. [4] and reruns it):
     - CBraMod reports **0.5373 ± 0.0108 balanced accuracy** on BCIC2020-3, five classes (Appendix E.3, Table 9).
     - It trains one model on all 15 participants' trials ("6,000 64-channel 3-second EEG samples").
     - It uses the competition's trial split: "60 trials per class are released for training purpose, 10 trials per class … for validation … and 10 trials per class … for test".
     - So it uses the same recordings, the same metric and the same participant pooling, on a cross-trial split. Only the test trials differ: LEAF scores trials 301–350, which are probably the validation release, while CBraMod scores the test release.
   - Evidence, today: on that official pooled split the concurrent CSBrain (arXiv 2506.23075, 2025-06-29) reports 0.6004 balanced accuracy, above both LEAF and CBraMod (Table 2).
   - Consequence: LEAF's 0.5453 is within CBraMod's ±0.0108 of 0.5373<!--calc-->. That is level with the closest prior comparable result, not a lead on a split no one else used.
   - Fix:
     - Set `prior_best` to "0.5373 [CBraMod], pooled 15 participants, competition test trials".
     - Set `at_publication` to "level with the best", or keep "no shared measure" with a basis sentence that names CBraMod and the difference in test trials.
     - Add CSBrain 0.6004 [concurrent] to `today` on the official split.
     - Rewrite the first Verdict sentence and `short` to match, delete "none pools participants", and add CBraMod to refs.json and the bib.

2. **Major: M12 misses the finding that actually undoes the "state-of-the-art" claim, which is baselines weaker than their own sources.**
   - Text at fault: the M12 section's rationale, "the split matches none of the 9 earlier Track 3 protocols … so the covert-speech 'state-of-the-art' claim rests on reruns".
   - Evidence:
     - The authors' CBraMod rerun on their split gives 0.4280 (v2 Table III(d); 0.4288 in v1 Table 1). CBraMod's own pooled result is 0.5373.
     - The LaBraM rerun gives 0.4819 against 0.5060 reported for LaBraM-Base in CBraMod Table 9.
     - SKILL.md names "a baseline weaker than its source" as the case that justifies an M12 section.
   - The current rationale (pooled vs per-participant scoring) is a protocol difference, not a deficiency. It also compares accuracy on per-participant models with pooled balanced accuracy.
   - The `behind` count needs at least 3 earlier works meeting a condition LEAF does not, with the best one read.
     - "Per-participant training" is not such a condition.
     - "Scored on the competition's released test trials" is such a condition. It is met by the competition entries [4] and CBraMod, and possibly by the 2021 TNSRE study. Recount it with CBraMod added (population 10, pooled cross-trial 1).
   - Fix: rebuild the M12 section around the rerun gap (0.4280 vs 0.5373<!--calc-->) and the different test trials, and read CBraMod at Appendix E.3. If fewer than 3 earlier studies score the released test trials, state the yardstick as "best comparable work" and name it, or drop `behind` and keep the finding in "Where the claims outrun the evidence".

3. **Major: M06 `ahead` by design does not hold, and `standard` fits the rules better.**
   - Text at fault: "ahead by design: neither earlier checkpoint-based speech decoder (Appendix) nor NeuroLM [5] has it", and slots M06 `verdict: "ahead"`.
   - Evidence, first point: one setting definition across slots.
     - M03 is judged `standard` from NeuroLM, a precedent outside speech.
     - M06 shuts out precedents from other signals. Yet the two parts of the design have direct precedents:
       - Scoring classes by cosine similarity to frozen text embeddings of class names is CLIP-style zero-shot classification, and the target cites CLIP as ref. [6].
       - An instruction-conditioned Q-Former is the instruction-aware Q-Former of InstructBLIP (2023).
     - The rules say published reviews count precedents from any signal when deciding novelty.
   - Evidence, second point: the prior population of 2 omits CBraMod.
     - CBraMod is a checkpoint-based imagined-speech decoder with a per-task head, cited by the target, so the count is 3 (see finding 4).
     - That does not change the usual design, but it shows the population is too thin to carry an absence claim.
   - Evidence, third point: on the reviewed task the component carries no result.
     - The headline comes from an MLP head that leaves it out (v3 Sec. 2.4).
     - The fine-tuned language path gives 0.5338±0.0078, within spread of the TSception rerun (0.5314) and level with CBraMod's own 0.5373.
     - Direct inference sits at chance (0.20).
     - writer_lessons: "A novel component shown once is 'standard'."
   - `not reported` would be wrong, because the paper does report this path for this task (0.5338; 0.20).
   - Fix:
     - Change M06 to `standard`.
     - Change the sentence to say the design combines CLIP-style class-name prototypes [cite the target's CLIP ref] with an instruction-conditioned query transformer, is new among EEG foundation models, but on covert speech adds nothing over a per-task head (0.5338 vs 0.5453 MLP; 0.20 direct).
     - Keep the existing critique paragraph.

4. **Major: the "2 earlier checkpoint-based speech decoders" count is wrong in M03, M06, the table and the Appendix.**
   - Text at fault: "Both earlier speech or language decoders built on a pretrained neural checkpoint (Appendix) [6], [7]"; "Both earlier checkpoint-based speech decoders (Appendix) fine-tune on one target dataset"; table cells "Per-task head (2)" and "Single-dataset fine-tuning (2)"; and Appendix "Prior unique decoders with a design label: 2".
   - Evidence: CBraMod (2024-12, before the 2025-03 cut-off) fine-tunes a pretrained EEG checkpoint with a per-task head on BCIC2020-3 imagined speech, one dataset at a time. The target cites it ([4] in v2) and reruns it, so the rule that "every decoder the target itself cites" enters the population applies.
   - Fix: make the counts 3 of 3 (per-task head; single-dataset fine-tuning), add CBraMod to both topic tables under slug-suffixed keys, and cite it. M03 stays `standard`, since NeuroLM decides it.

5. **Minor: the v1→v2 "split change" is overstated.**
   - Text at fault: "Between v1 (training on trials 1–300) and v2 (1–250)…" and the question "…when the training trials changed from 1–300 to 1–250?"
   - Evidence: v1 Table 11 reads "First 300 trials train, remaining trials test (validation drawn from training set)".
     - v1 also held out validation trials from trials 1–300, so v2's 1–250 / 251–300 may describe the same partition in more detail.
     - The test trials (301–350) are the same in both versions.
     - The real anomaly is that every rerun changed (TSception 0.5360→0.5314, CBraMod 0.4288→0.4280, LaBraM 0.4822→0.4819) while LEAF's 0.5453 and 0.4317 did not.
   - Fix: write "v1 drew validation from its first 300 training trials and v2 fixes it to 251–300; the baselines were rerun (TSception 0.5360→0.5314) while LEAF's 0.5453 and 0.4317 are unchanged", and reword the question to match.

6. **Minor: the claim that v3 has "the same fine-tuned numbers" is only partly true.**
   - Text at fault: "v3 assigns the same fine-tuned numbers to an MLP head" (Where the claims outrun the evidence).
   - Evidence:
     - v1 Sec. 3.6 / Table 3 credits text embeddings on OpenBMI-MI (0.8144) and SEED (0.7011).
     - v3 Table 7 gives the MLP path 0.8134 on OpenBMI-MI and 0.7011 on SEED. Only SEED (and BCIC-Speech, 0.5453) is identical.
     - v2 is also internally inconsistent here: Table IV gives the full model 0.8144 on OpenBMI-MI, while Table III gives 0.8134.
   - Fix: name the identical values (SEED 0.7011, BCIC-Speech 0.5453), and optionally add the v2 Table III/IV mismatch as support for the question about which path produced the tables.

7. **Minor: there is a process note before the Appendix.**
   - Text at fault: "and NeuroLM, read in full, generates tokens" (M06 section).
   - Fix: delete "read in full".

8. **Minor: state-of-the-art cells do not follow the same-condition rule.**
   - Text at fault: M03 table cell "[[1]](#ref-1) (2025): 0.5453 BAcc", where the target is cited as its own state of the art (a known defect), and the M03 line "on the BCIC-Speech split LEAF's 0.5453 (2025) is best".
   - Evidence: on the pooled competition split the best results are CBraMod 0.5373 (prior) and CSBrain 0.6004 [concurrent]. On LEAF's private split only the authors' own models exist.
   - Fix:
     - Set the M03 cell to "–", or to "CSBrain (2025): 0.6004 BAcc, pooled, competition test trials" with the condition stated.
     - Keep the M12 cell only if its text states that it is per-participant scoring on the test release. It is a different condition from LEAF's, which is acceptable only because the M12 verdict is about protocol.

9. **Minor: the "4.94 points higher" comparison mixes protocols.**
   - Text at fault: "trials 301–350 are the validation release, where a per-participant model scored 4.94 points higher in 2020<!--calc-->".
   - Evidence: Lee et al. trained per participant, while LEAF pools participants. The sentence is already conditional ("If trials follow…"), but it reads as a like-for-like gap.
   - Fix: add "with per-participant models" right after "4.94 points higher", or replace the comparison with the pooled CBraMod comparison from finding 1.

10. **Minor: the body length is at or over the cap.**
    - Evidence: by my count the text from "## Verdict" to the Appendix is about 7,115 characters with the components table included. That is above 7,000 if the gate counts the table.
    - Fix: confirm with check_review.py. When adding CBraMod, cut the M06 critique paragraph and the duplicated SOTA sentences rather than growing the body.

Citations: all arXiv ids resolve to the listed titles and dates. The Du-IN DOI 10.52202/079017-2542 (NeurIPS 37, 79996–80033), Frontiers 10.3389/fnhum.2022.898300 (16, 898300) and Life 10.3390/life14111501 (14(11), 1501) match Crossref. NeuroLM's first public date is 2024-08-27; the review says 2024, which is correct. No language, banned-word or slot-code problems in `short`.

Count: 10 findings (4 major, 6 minor).

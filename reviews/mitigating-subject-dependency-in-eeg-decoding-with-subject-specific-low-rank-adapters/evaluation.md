Evaluator: a language model separate from the writer

# Evaluation: Mitigating Subject Dependency in EEG Decoding with Subject-Specific Low-Rank Adapters (arxiv-2510.08059)

Sources checked: target text layer (v2, 2026-02-20, sha256 87dc61cf...), Tables 1-7, Sec. 1, 2, 5.1, 6.1, 7.1-7.4, 8, 9, App. B-D; Défossez et al. notes entries; Zhang et al. 2026 (arxiv-2605.24524) Abstract, Sec. 3-4 and Table 3; Zhang and Liu 2026 Table 1; Semenkov et al. 2026 (arxiv-2608.01481-megmasc) abstract; arXiv API for all ten arXiv ids; Crossref for the three journal DOIs. Body length per check_review.py rule: 6,926 characters (within 2,500-7,000). No Japanese, no pipeline words before the Appendix, no slot codes in `short`. Every DOI and arXiv id matches its title, venue and year; prior / [later] labels are right for a 2025-10 first public date.

Arithmetic checked and correct: 41.94-40.60 = 1.34; 41.3-40.60 = 0.70; 6 of 17 Table 1 settings exceed 41.3 (41.44, 41.62, 41.65, 41.74, 41.81, 41.94); 190k/1,968k = 9.7%; zero-shot means 37.44 (SuLoRA) and 39.89 (EEGNeX) over S1-S9 of Table 2; S1 gap 25.23; 1,464/1,363 = 1.074.

## Findings

1. **Major. Standing "today" and the M03 state-of-the-art cell compare across protocols.**
   Text at fault: "and today below the 44.4% of a later pooled decoder on a 1,464-candidate pool [3]" (Verdict); "The best later result on this benchmark ... 44.4% top-1 among 1,464 Gwilliams candidates under a stimulus-identity split [3] (2026), 2.5 points above the paper on a 7% larger pool"; slots.json M03 `sota` "44.4% top-1, 1,464 Gwilliams candidates"; verdict.json `standing.basis` "a later pooled decoder is 2.5 points higher on a 7% larger pool".
   Evidence: [3] does not use the Défossez split. It uses fixed-duration windows and a stimulus-identity split (Sec. 3, "We therefore split by stimulus identity"), a different backbone (Dense-TCNN), and a different pool. "This benchmark" is wrong, and the rules allow a state-of-the-art cell only for the same task and condition. [3]'s own Table 3 also reports the Défossez-type backbone, "Exp-dilated (L = 5)", at 41.9 ± 0.9 R@1 on the same 1,464-candidate split. On [3]'s protocol the Défossez decoder is level with the target's 41.94, so the 2.5-point gap belongs to the backbone change, not to a better subject treatment.
   Fix: set the M03 `sota` cell to "–", or relabel it as a different condition outside the table. In the Verdict and `standing.today`, say that no later result uses the same split. Name [3] as the closest later result (different split and backbone), and say that its Défossez-type reference scores 41.9% while a new backbone scores 44.4%. Change "this benchmark" to "the same dataset under a stimulus-identity split". Apply the same correction to `short`/`standing` and to linkedin.txt.

2. **Major. The `ahead` verdict for M03 rests on a population that leaves out the target's own second task, and the target's own cited close prior goes unnamed.**
   Text at fault: "none of six earlier pooled speech or language decoders with subject parameters factorises them this way (Appendix)"; Appendix inclusion rule "Excluded: ... non-language tasks".
   Evidence: v1 (the first public version, 2025-10) evaluates only EEG motor imagery (notes v1a), and half of v2's experiments are motor imagery (Tables 2, 3, 7). The design was therefore first claimed for a non-language task, but the novelty boundary excludes non-language decoders and gives no reason for that. The target's Sec. 2 cites close priors on that side: Liang et al. 2024 (BMC Bioinformatics, doi 10.1186/s12859-024-06024-w), which "learn a shared subject-invariant feature space while applying lightweight subject-specific transformations to correct individual distortions", and Ma et al. 2019 (subject-dependent bias terms or linear transformations). It also mentions "subject-conditioned batch normalization and adaptive feature modulation". The review names none of them, and no counterexample hunt over pooled EEG/MEG decoders of any task is recorded. The rules say novelty counts precedents across signals unless a narrower boundary is justified, and that the target's own reference list must be checked for priors.
   Fix: widen the population to pooled EEG/MEG decoders with per-subject parameters in any task, motor imagery included. At minimum, run the low-rank or LoRA near subject or participant search over them, name Liang et al. 2024 as cited by the target, and state whether its subject-specific transformation is a low-rank weight correction. Otherwise, give the language-only boundary a stated reason in the Appendix and narrow the Verdict wording to "for speech and language decoding". Keep `ahead` only if the widened hunt finds no shared-plus-low-rank prior.

3. **Major. The motor-imagery criticism attacks the wrong row.**
   Text at fault: "The per-subject low-rank control is 'trained from scratch' (Sec. 7.4) and scores 25.81% on four classes with the transformer (Table 3), chance level; beating it does not 'prove' the hybrid design." It also supports the Verdict's "The motor-imagery controls are weaker than their wording".
   Evidence: the sentence "It proves that our hybrid architecture is more effective..." (Sec. 7.4) concerns "LoRA EEGNex". That control scores 53.60% on IV-2a, which is not chance (the subject-agnostic model scores 55.00%). The authors say the control tests "if the performance gain is simply an artifact of having a certain number of trainable parameters per subject". Yet Table 3 gives it 10,980 active parameters against 64,740 for EEGNeX SuLoRA (PBT: 135,712 against 935,588). The control does not match parameters, so it cannot test what the authors claim, and that is the real overreach. The PBT row at 25.81% is a second, weaker point.
   Fix: rewrite the bullet around the active-parameter mismatch in Table 3 (10,980 vs 64,740), quote the "artifact of having a certain number of trainable parameters" sentence, and mention the chance-level PBT control as secondary. Adjust the Verdict sentence and linkedin.txt to match.

4. **Minor. The parameter-parity claim uses the baseline the review rejects for the gain claim.**
   Text at fault: "it keeps accuracy with half, or at rank 8 a tenth, of the subject parameters" (Verdict); "Rank 8 reaches 40.32% ... against 40.60% for the re-run full layer"; "Parity at a lower parameter count survives."
   Evidence: the review rejects the accuracy gain because the re-run baseline (40.60) is below the published 41.3. Against the published 41.3, every rank-4 and rank-8 setting is lower, with rank 8 at 40.32, 0.98 points below. The tenth-of-parameters parity holds only against the re-run.
   Fix: "keeps accuracy with half of the subject parameters; at a tenth it is 0.3 points below the re-run layer and about 1 point below the published one<!--calc-->".

5. **Minor. A question asks something Table 7 already answers.**
   Text at fault: "Are the ± values of the subject-specific rows in Table 3 between-subject or between-seed".
   Evidence: the EEGNeX IV-2a per-subject values in Table 7 have mean 59.36 and population SD 14.42, exactly the Table 3 entry (PBT: 44.16, SD 12.19). The ± values are between-subject.
   Fix: cite Table 7 in the "between-subject spread" bullet as the proof, and keep only "what are SuLoRA's per-subject accuracies?" as the question.

6. **Minor. The zero-shot overstatement does not credit the authors' own caveat.**
   Text at fault: "'SuLoRA supports zero-shot generalization' (Sec. 7.2) overstates Table 2".
   Evidence: Sec. 9 says "leveraging this for true zero-shot generalization to new subjects remains future work". That is an internal inconsistency the authors flag themselves.
   Fix: add "which Sec. 9 itself calls future work" so the point reads as an inconsistency in the paper and is credited to the authors.

7. **Minor. The selection-on-test point ignores the authors' α ≈ 3r rule.**
   Text at fault: "the missing rule for choosing α (Sec. 9)"; question "How were rank 64 and α = 192 chosen".
   Evidence: Sec. 7.1 and Sec. 9 state "α ≈ 3r works well". The best setting (r=64, α=192) follows that rule. Under the rule, the selection runs over five ranks (39.04, 40.32, 40.68, 41.44, 41.94), two of which exceed 41.3. The selection effect is real but smaller than "17 settings" implies.
   Fix: credit the α ≈ 3r heuristic and say the choice of rank 64 among the α = 3r settings was still made on test scores<!--calc-->. Ask how the rank was chosen.

8. **Minor. The M12 heading states as fact what the review leaves open.**
   Text at fault: "### M12 Evaluation: selection and stopping on the test segments".
   Evidence: whether stopping used half of the test set is kept as an open question ("Did MEG early stopping use the BrainMagick validation split or half of the test segments (Table 6)?") and as an open item in verification_status.
   Fix: "### M12 Evaluation: settings selected on the test segments".

9. **Minor. One "claims outrun" bullet is version history, not an overreach.**
   Text at fault: "The MEG speech result first appeared in version 2 (February 2026); version 1 (October 2025) had motor imagery only."
   Evidence: this sentence reports no claim of the paper's, and the reference entry [1] already says it. The second half of the bullet ("publicly available" in Sec. 1 vs "will be released" in App. D) is a real inconsistency and should stay.
   Fix: drop the first sentence from the bullet, or move it to the header line.

10. **Minor. linkedin.txt carries findings 1 and 4 and loses the baseline qualifier.**
    Text at fault: "rank 8 stays within 0.3 points of the full layer"; "A later pooled decoder reaches 44.4% on a slightly larger candidate pool."
    Evidence: the 0.3 points are against the re-run layer (40.60), not the published 41.3 (finding 4). The 44.4% comes from a different split and a different backbone, and the Défossez-type backbone reaches 41.9% there (finding 1). "Sits at chance on one network" is true for PBT, but it is not the control the authors' "proves" refers to (finding 3). The other lines match the review: the six earlier decoders, the 17 settings, the re-run baseline and the hundreds-of-participants need.
    Fix: "within 0.3 points of the re-run full layer"; "A later decoder reaches 44.4% under a different split with a new backbone; the same work's Défossez-type reference reaches 41.9%"; replace the chance-level line with the parameter-mismatch point.

Count: 10 findings (3 major, 7 minor).

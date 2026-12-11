Evaluator: a language model separate from the writer

# Evaluation: assembling-the-mind-s-mosaic-towards-eeg-semantic-intent-decoding (arxiv-2601.20447)

Files evaluated: the review .md, verdict.json, slots.json, the review .json, the M06 audit, claims.md, notes.json, plan.json, linkedin.txt. Source: papers/arxiv-2601.20447/source/sc_text.txt (arXiv v1, sha256 c9cb92fc…; this is the target article). Comparators: papers/doi-10.1038-s41598-025-29587-x (Jo et al., article.xml Tables 1-2) and papers/arxiv-2603.03312 (SEMKEY, Table 2). Gates: check_review.py gives 0 FAIL / 0 WARN, 6,946 body characters.

Checks that held: the target numbers quoted in the body (Tables 3, 4, 5, 8, 9, 10, 13, 14, 6) match the source; the "not evenly distributed" quote and the 200-per-category versus 515-sentence conflict are correct; UMA does use Hungarian matching of gold units to all K slots before the τ = 0.8 threshold (Algorithm 2; App. D.2); the prior, concurrent and later labels are correct for a 2025-10 first public date (Neuro2Semantic arXiv v1 2025-05-31 is concurrent; Jo et al. arXiv v1 2024-05-10 is prior); all arXiv ids and the three DOIs match their titles (arXiv API and the DOI resolver's records checked); no banned words appear before the Appendix; `short` has no slot codes.

## Findings

1. **major: the standing claims there is no shared measure, but BLEU-1 on ZuCo is one, and the target falls below the prior no-teacher-forcing results.**
   Text: "No earlier study reports the embedding measures of this paper [[1]] … and no later study reports these measures." (Verdict); verdict.json `"at_publication": "no shared measure"`, `"prior_best": null`; `short`: "No shared measure with earlier work".
   Evidence: the target reports BLEU-1 on ZuCo SR/NR/TSR (Table 9: 0.0754, 0.0556, 0.0543). The prior [10] (Jo et al., arXiv v1 May 2024), which the review already cites, reports ZuCo BLEU-1 without teacher forcing: BART trained and tested on EEG gets 13.7 ± 0.8 % on SR+NR+TSR v1.0, and trained and tested on random noise it gets 14.2 ± 0.9 % (Table 1). On SR v1.0+NR v1.0+NR v2.0 the figures are 11.6 % and 11.8 % (Table 2). The [concurrent] SEMKEY (arXiv 2603.03312, Table 2, sentence-disjoint split, no augmented references) reports BLEU-1 8.98 % for SEMKEY, 7.84 % for GLIM and 11.90 % for earlier models without teacher forcing. The conditions differ: the target trains one model per subject with a random 8:2 trial split and scores each task separately, while [10] pools subjects with a sentence-level split. So this is not a like-for-like anchor. Still, it is the nearest shared measure, and the target's BLEU-1 is about half the noise-input baseline of [10]<!--calc-->, even though the target's split is probably easier.
   Fix: rewrite the first Verdict sentence and `standing` to name BLEU-1 on ZuCo without teacher forcing as the nearest shared measure. Give the prior best as [10] (BART, 13.7 % EEG, 14.2 % noise input, pooled subjects, sentence split) and say the target's 0.054–0.075 sits below it under a different split. Add SEMKEY and GLIM as [concurrent], with SEMKEY at 8.98 %. Set `prior_best` accordingly and correct `short`.

2. **major: "every baseline and ablation … scores below" the brain-free floor is false, and so is "the set stage's contribution is not sized".**
   Text: "Its benefit is not sized, because every baseline and ablation in Tables 3 and 5 scores below a brain-free output of the most frequent corpus words (Chisco unit accuracy 0.1215, Table 8)." (Verdict). Also "The set stage's contribution is not sized …" (M06), and the matching lines in linkedin.txt and `short`.
   Evidence: in Table 5 the w/o LLM ablation has Chisco UMA 0.5617, far above 0.1215. At sentence level the floor is beaten. On Chisco, w/o Set has SRS 0.5506 against 0.5465 for the TopK-prior (Table 8). On Clinical, w/o Set has SRS 0.5721 against 0.5418, and the full model 0.6651. On ZuCo SR, Seq-Decode has SRS 0.6171 against 0.5681 for the TopK-prior, and the target 0.6982. So the gap from set to no-set and from set to sequence is measured above the floor on SRS. It is about 0.07 SRS on Chisco (0.6206 − 0.5506)<!--calc--> and about 0.08 on ZuCo SR (0.6982 − 0.6171)<!--calc-->. What sits below the floor is only the concept-level UMA of the set-free comparators.
   Fix: limit the claim to concept-level UMA ("the set-free comparators fall below the brain-free floor on unit accuracy, so the UMA gap is uninformative"). State that on SRS the set stage adds about 0.07 (Chisco) and about 0.08 over Seq-Decode (ZuCo SR) above the floor. Then decide whether M06 is ahead by design *and* by result. Make the same edits in linkedin.txt and `short`.

3. **major: "the advantage over Neuro2Semantic holds only in the embedding space the model is trained to match" ignores the target's own off-space scores.**
   Text: Verdict, last sentence; M12 section ("This limits the claim … to the authors' own measures"); `short` ("beats a re-run rival on its own embedding score but not on BLEU"); linkedin.txt.
   Evidence: in Table 3, BERTScore-F1, which does not use the Doubao space, favours the target over Neuro2Semantic on all three ZuCo tasks: 0.4640 vs 0.4296 (SR), 0.4423 vs 0.3865 (NR) and 0.4431 vs 0.4158 (TSR). In Table 9, WER also favours the target on all three: 1.0618 vs 1.2158, 1.0594 vs 1.0940 and 1.0520 vs 1.0971. BLEU-1 favours it on SR (0.0754 vs 0.0689). Only BLEU-1 on NR and TSR favours Neuro2Semantic. SRS favours the target on all three tasks, not only SR (0.6094 vs 0.4445; 0.5956 vs 0.4591). The Table 10 drop from 0.6596 to 0.2082 comes from retraining and scoring in Qwen3 while the UMA threshold stays at 0.8, which was calibrated on Doubao (App. D.2). Qwen3 similarities run lower (Table 6: MUSexp 0.4567 Qwen vs 0.5244 Doubao, private data). SRS barely moves (0.6651 → 0.6271), and the MUS lead over baselines persists in Qwen3 (Table 11). So the drop says the threshold does not transfer. It does not show that the advantage exists only in Doubao.
   Fix: replace the sentence with this position: the lead over Neuro2Semantic holds on SRS, BERTScore and WER for all three ZuCo tasks and on BLEU-1 for SR; it reverses only on BLEU-1 for NR and TSR, and all of these numbers sit below the BLEU-1 levels in finding 1. Reword the Table 10 point as threshold dependence (a fixed τ = 0.8 across embedding models), marked as an inference. Correct "no study on these datasets scores a decoder in an embedding space held out from its training", since the target itself reports BERTScore. Correct `short` and linkedin.txt.

4. **minor: WER is presented selectively.**
   Text: "Seq-Decode has the lowest WER on NR (0.8646 against 1.0594, Table 9)".
   Evidence: in Table 9, Seq-Decode or Multi-Cls has a lower WER than the target on every dataset: SR 0.8543 vs 1.0618, TSR 0.8842 vs 1.0520, Clinical 0.9344 vs 0.9635, Chisco 0.9949 vs 1.0361 and ChineseEEG-2 1.0896 vs 1.0747 (on this last one the target beats Multi-Cls but not by much). This is a stronger and more general point than the NR-only one.
   Fix: "the set-free baselines have lower WER than the target on all three ZuCo tasks and on Clinical and Chisco (Table 9)".

5. **minor: the M12 verdict "not reported" does not fit the evidence.**
   Text: "Verdict: not reported, because the number of random splits and whether test sentences repeat training sentences are not stated (App. A)."
   Evidence: the evaluation is reported, and it includes the brain-free nulls that the review's own usual-approach line asks for: Random-, TopK- and Freq-prior and label-random (App. C.5, Table 8), plus a random-embedding control (Table 10). The review credits these only inside M06. A missing split count is a seeds-type gap. Rule 10 lets it decide a verdict only if it undoes a named conclusion. Sentence overlap could undo one: Clinical has 515 sentences, test-word OOV of 0.1215 (Table 6), and "five categories with 200 sentences each" (App. B). But the text does not tie the gap to a conclusion.
   Fix: either give M12 a real verdict ("standard": it uses brain-free nulls like [8] and [6], but no noise-input retraining as in [5], [9] and [10]), or state which conclusion the unstated sentence overlap would undo, for example the Clinical UMA of 0.6596.

6. **minor: the Verdict overstates the clinical inconsistency by location.**
   Text: "Sec. 3.1 describes one participant imagining 515 sentences; App. B describes a keypress concept judgment".
   Evidence: Sec. 3.1 itself also says "the participant completed a memory-judgment task to decide if each sentence related to a target topic". The conflict is inside Sec. 3.1 as well as between Sec. 3.1 and App. B.
   Fix: "Sec. 3.1 calls it imagined speech and, in the next sentence, a memory-judgment task; App. B describes a keypress concept match …".

7. **minor: the state-of-the-art cell for M06 uses the target's own re-run on the target's own metric.**
   Text: the M06 row, "SRS 0.6982 vs 0.5211 for a [concurrent] re-run decoder [[2]]".
   Evidence: rule 4 asks for state-of-the-art cells on the same task and condition. SRS is defined by the target, and both numbers come from the target's Table 3, so this is not a field state of the art. Under finding 1, the like-for-like measure on ZuCo is BLEU-1 without teacher forcing, under different splits.
   Fix: use "–", or put the BLEU-1 comparison with its conditions named (split, pooling, teacher forcing).

8. **minor: standing uses arXiv v1 numbers, not the first-public OpenReview version.**
   Text: the review .json `verification_status.open_items`: "Numbers are from arXiv v1; the OpenReview submission version (2025-10) was not compared value by value."
   Evidence: writer_lessons requires the standing at first public to use the first-public version's numbers. Tables 8 and 10 (App. C.5 and E) read like rebuttal additions, and the M06 conclusion rests on them. I could not reach OpenReview (challenge 403).
   Fix: compare the October 2025 submission PDF with v1 for Tables 3, 8, 9 and 10. If the brain-free baselines were added later, say that the floor comparison dates from the camera-ready version. In any case, remove the process sentence from open_items wording if it is published.

9. **minor: two citations have the wrong venue and year.**
   Text: ref 3, "*arXiv (AAAI 2022)*, 2021", and ref 4, DeWave, titled with the NeurIPS title but linked to arXiv 2309.14030, whose title is "DeWave: Discrete EEG Waves Encoding for Brain Dynamics to Text Translation".
   Evidence: Wang & Ji appeared in AAAI 2022 (vol. 36, no. 5; doi 10.1609/aaai.v36i5.20476). The DeWave arXiv title differs from the proceedings title.
   Fix: ref 3 becomes *Proceedings of the AAAI Conference on Artificial Intelligence* 36(5), 2022, with the DOI added. For ref 4, keep the NeurIPS title and note that the arXiv version is titled differently, or leave it as is. The title mismatch is cosmetic.

10. **minor: linkedin.txt carries the errors from findings 1-3.**
    Text: "No shared measure with earlier work", "but trails on BLEU-1 on the two other ZuCo tasks", "every baseline and ablation scores below a no-EEG list of the most frequent words", "changing it drops clinical unit accuracy from 0.6596 to 0.2082".
    Evidence: see findings 1-3. The post also omits that the target leads Neuro2Semantic on BERTScore and WER on all three ZuCo tasks, and that the target's ZuCo BLEU-1 is below the prior noise-input baseline of [10].
    Fix: regenerate the post from the corrected Verdict. Suggested bullets: "Nearest shared measure, ZuCo BLEU-1 without teacher forcing: 0.054–0.075, below the 0.137 (EEG) and 0.142 (noise input) of an earlier evaluation under a different split"; "Leads the re-run Neuro2Semantic on embedding similarity, BERTScore and WER on all three ZuCo tasks, trails on BLEU-1 for two"; "Unit accuracy uses a 0.8 threshold tuned on one embedding model and oracle slot matching, so random reference words still score 0.26 on ZuCo SR".

Count: 10 findings (3 major, 7 minor).

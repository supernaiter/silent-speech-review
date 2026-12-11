Evaluator: a language model separate from the writer

# Evaluation: The effect of perceived auditory feedback on speech BCI decoding performance (doi-10.1016-j.clinph.2025.2111403)

Source checked: wiki source text (publisher's version, Radboud repository, CC BY; online 2025-10-26, Crossref issued 2025-12). The version is the target article.

## Standing check (question 1)

- The "first of its kind" standing holds within neural decoders. Evaluator searches: (a) the whole collection for "masking noise / masked auditory feedback / auditory feedback was masked / delayed auditory feedback / noise-masked", keeping papers with 10+ decoding and 10+ neural-recording terms. This gave 18 papers: reviews, the target, Chen et al. 2024 (causal vs non-causal decoding), Angrick/Herff synthesis papers that cite behavioural DAF work, and a perception study with masked words. None decodes produced speech under masked or altered feedback. (b) Web searches for ECoG/EEG/MEG/intracortical decoding under masking, white or pink noise, Lombard, delayed or altered feedback found nothing earlier. ECoG/MEG altered-feedback work (pitch shift, DAF; e.g. Ozker 2020, which the target cites) analyses responses, not decoders, so it is correctly outside the inclusion rule. As far as the publisher page shows, Sato et al. (J. Neural Eng. 2026, bioRxiv 2024-05, 10.1088/1741-2552/aeb68d) uses overt, minimally overt and covert speech without a masking condition.
- Wang et al. 2026 is correctly [later]: received 2026-03-18, accepted 2026-07-03, issued 2026-07-27; no earlier preprint found. The numbers check out: EEG-Conformer Vocabulary-Overt 69.83%, Vocabulary-Overt-noisy 57.29%, six words, one participant.
- No stronger matched prior exists, so prior_best null is right.

## Findings

1. **Major: the authors' own data contain a control the review misses, and the review presents a confound as a strength.**
   Text at fault (M04): "The paper does, with noise shaped to each speaker's spectrum and a loudness meter (Sec. 2.2)." and "Masking is the cleaner contrast".
   Evidence: Sec. 2.2 says both tasks had overt, whispered and mimed trials in random order ("The second speech task had the same structure, conditions, and instructions as the first task"). Only overt trials were analysed. The real-time volume indicator, and the switch from Presentation to Psychtoolbox, were used only in the MaskedFeedback task. So the masked arm differs from the feedback arm in four ways: the noise; an on-screen meter that the participant had to watch and keep under a marker (an extra visual-feedback and dual-task load); different presentation software; and its fixed second position. The mimed trials are unheard in both tasks, so they are a built-in control for order, fatigue, noise and meter effects. If mimed accuracy also drops from task 1 to task 2, the overt drop cannot be attributed to lost auditory feedback.
   Fix: in "Where the claims outrun the evidence", add the confound that the meter was present only in the masked task (Sec. 2.2), next to task order. Drop "cleaner" or qualify it. Add to Questions or Next: "Decode the mimed trials of both tasks; a drop of similar size would point to order, noise or meter, not to auditory feedback."

2. **Major: the 7-study prior population uses an inconsistent rule and misses a same-group prior, and verdict.json disagrees with the body.**
   Text at fault: "Of 7 earlier neural decoders ... sEEG [[8]]" (body, table and Appendix "Prior: 7 unique studies"), and verdict.json basis "the six earlier within-participant comparisons".
   Evidence: Soroush et al. 2023 [8] is included, although it does speech-activity detection (speech vs non-speech) rather than the decoding of speech content that the inclusion rule requires. Under the same leniency, the group's own earlier paper must also be included: Schippers et al., "Don't put words in my mouth: Speech perception can generate False Positive activations in speech motor cortex" (medRxiv 10.1101/2024.01.21.23300437, 2024-01; in the collection as pmc-10854295-falsepos; journal version J. NeuroEng. Rehabil. 2025, 10.1186/s12984-025-01689-7). It uses the identical Do-Re-Mi overt/whispered/mimed HD-ECoG task in five participants and trains production decoders for overt and for mimed sounds (mimed average 83.90%, chance 64.08%). The audit excluded it as "perception against production, no unheard articulated condition". That reason is wrong because the paper has a mimed condition. It is also a same-group prior, which the rules require to be counted, and it very likely shares the paradigm and possibly participants with the target. verdict.json says "six" while the body says 7 (usual_approach.pids lists 6, while n = 7).
   Fix: apply one rule. Either exclude speech-detection studies (drop [8]; count 6 of 6) or include both detection studies (add the 2024 Schippers et al. preprint as a same-group prior; count 8 of 8, all mimed). Use the same number in the body, table, Appendix, slots.json, audit and verdict.json basis. Mention the group's earlier overt/mimed task in the M04 "Usual approach" line, since the masked task extends it.

3. **Minor: the basis for M04 `ahead` should be "first demonstration in neural decoding" with an explicit boundary, not "by design".**
   Text at fault: "Verdict: ahead by design, repeated in all three participants." and, in the Verdict, "masking separates hearing from phonation".
   Evidence: Herff et al. 2011 ran the same contrast: audible speech while hearing music on headphones against normal audible speech, nine speakers, EMG recognizer, with WER "usually in the same region as the aud recordings" (Sec. 4.5). The rules say published reviews count precedents from any signal unless a narrower boundary is justified explicitly. The review's prose gives a reason ("the cortical question is new"), but the Appendix rule only lists "non-neural sensors ... excluded". With a fixed task order and the meter in only one arm (finding 1), "by design" also overstates the design. The paper's priority is being the first neural-decoding test of this contrast. Herff 2011 found no clear loss on EMG, which is worth one clause.
   Fix: "Verdict: ahead as the first demonstration in neural decoding (three participants); the contrast itself was run on muscle signals in 2011 [10]." Add one Appendix sentence: "Non-neural sensors are excluded because they record articulator output, not the cortical feedback loop the target tests; the one earlier non-neural masking study is [10]."

4. **Minor: the Willett and Luo counter-evidence is presented as the review's own finding, without crediting that the authors cite and answer it.**
   Text at fault: "The claim that people who cannot vocalize will decode worse is not supported: in people with ALS, losing the voice cost 2.1 points..." and the matching bullet.
   Evidence: Sec. 1 reads: "high decoding accuracies have been reported for individuals producing unintelligible or mimed speech, comparable to accuracies obtained with overt speech (Luo et al., 2023; Willett et al., 2023). Yet, vocalized and mimed speech are behaviorally different processes ... (e.g., laryngeal activation during vocalization)". The review's numbers are correct (9.1→11.2% and 23.8→24.7% WER; 90.59% vs 85.18%).
   Fix: credit the authors' citation in Sec. 1 and answer their objection. Miming removes phonation and feedback together, so it should cost at least as much as losing feedback alone, yet the cost was 0.9 to 2.1 WER points and 5.4 accuracy points. Also say that these participants were tested in each mode on different days with separate decoders, so the comparison is indirect.

5. **Minor: in the bootstrap critique, an inference is worded as fact, the p-value is approximate and the proposed fix cannot be done.**
   Text at fault: in the Verdict, "the within-subject p-values compare ten bootstrap means per task, not independent trials"; in the bullet, "gives p = 0.00017 by the normal approximation"; in Next, "test the task difference over held-out repetitions paired by fold".
   Evidence: the paper does not state how many bootstrap samples were drawn or what was resampled (Sec. 2.7). Because U = 100 is the maximum, n1·n2 = 100, and only 10 vs 10 reproduces both reported p-values. The normal approximation gives p = 0.00016 without and 0.00018 with continuity correction (for U = 98: 0.00029 and 0.00033), so 0.00017 is not reproduced exactly. Repetitions cannot be paired by fold, because the tasks have 10 and 12 repetitions with no repetition-level match between them.
   Fix: Verdict: "...and the reported U values imply ten bootstrap samples per task, not independent trials". Bullet: "gives p ≈ 0.0002 by the normal approximation". Next: "test the task difference with a permutation of task labels over held-out epoch-level predictions, using ten repetitions per task" (or a binomial or mixed model over held-out epochs).

6. **Minor: the relative drop is computed from range ends that need not belong to the same participant.**
   Text at fault: "The target's range falls by 20% and 21% relative at its two ends<!--calc-->".
   Evidence: Sec. 3.3 gives only ranges. The lowest score in one task and the lowest in the other may come from different participants (Fig. 4A).
   Fix: either write "the ranges' lower and upper ends fall by 20% and 21% relative; per-participant values appear only in Fig. 4A", or read the per-participant bars from Fig. 4A.

7. **Minor: the table cell gives the count twice.**
   Text at fault: "Audible against mimed or mouthed speech (of 7 prior) (7)".
   Fix: set the field to "Audible against mimed or mouthed speech" so that the rendered cell gives the count once, using the corrected number from finding 2.

8. **Minor: the Appendix and JSON contain a banned process phrase.**
   Text at fault: in the Appendix, "one of them [[6]] has no source text in the collection and is labelled from its abstract"; in the JSON (verification_status), "source text in the collection; its design is taken from its abstract."
   Evidence: the writer lessons ban process notes of the "source text" / "without text" kind in published text and JSON.
   Fix: "one of them [[6]] is classified from its abstract", and the same in the JSON.

## Checked and correct

Accuracies 45.6-61.9% and 36.4-48.9%; U = 100, 98 and 100; louder speech in participants 1 and 3 (Sec. 3.1); rest HFB higher in the Feedback task for participants 1 and 3; 10 vs 12 repetitions; the "may be less reliable" quote (Sec. 4); varying noise levels proposed by the authors (Sec. 4); synthesized-voice feedback recommended (Sec. 4); the Anumanchipalli and Herff quotes; Wang's numbers and dates. Wairagkar 2025 is correctly marked as not cited by the target (the target cites Wairagkar et al. 2023, IEEE NER, a different paper). All ten DOIs match their titles, venues, volumes and years. English only; no pipeline words before the Appendix; body 6,926 characters by the checker's rule (under 7,000); `short` has no slot codes; no M12 section; all state-of-the-art cells are "–".

Count: 8 findings (2 major, 6 minor).

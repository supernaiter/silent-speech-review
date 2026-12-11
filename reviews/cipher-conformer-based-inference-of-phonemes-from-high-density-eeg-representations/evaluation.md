Evaluator: a language model separate from the writer

# Evaluation: CIPHER (arxiv-2604.02362)

Source checked: the arXiv v1 PDF text (22 Mar 2026, sha256 f63d5dd9...), which is the target version. Gate rerun: check_review.py 0 FAIL, 0 WARN, body 6,888 characters. All 10 DOIs match their titles, venues and years on Crossref. arXiv 2605.00865 (v1 22 Apr 2026) and 2505.15355 (21 May 2025) match their titles. Every Table 4, 5, 6, 8, 9 and 11 number quoted in the review matches the paper. The arithmetic checks out: (0.75+0.80+0.75)/3 = 0.767, and 0.767-0.671 = 0.096.

## Findings

1. **major. The M12 `ahead` has an earlier counterexample, and the absence claim is not backed by the audit.**
   - Text at fault: "The evaluation design is ahead: none of the 7 earlier decoders of heard sub-word units tests on unseen participants (Appendix)." The same claim appears in the M12 section ("Verdict: ahead, by design"), in the table row, in slots.json and in linkedin.txt ("none of the 7 earlier decoders of heard sub-word units we found did that").
   - Evidence: Brandmeyer, Farquhar, McQueen and Desain 2013 (*PLoS ONE* 8(7) e68261, doi:10.1371/journal.pone.0068261; wiki `pmc-3708957-native`) decodes heard phoneme-category contrasts from single-trial scalp EEG. It tests across participants: "In each main fold of the data, one participant's data served as a test set (for estimating cross-participant performance generalization), while the remaining participants' data formed the classifier training set." Native English listeners reached 72% (cross-participant) against 64% (within-participant). The study fits the review's own inclusion rule, but it is not among the 104 audited candidates.
   - The M06 audit has `fulltext_pattern: null` and `recall_sample: []`. The Appendix nevertheless reports a 69-record search of the source texts as a recall sample.
   - Rules.txt also says novelty counts precedents from any signal. Held-out-participant testing is common in EEG decoding generally.
   - Fix:
     - Add Brandmeyer 2013 to the population (8 prior studies, 1 of which tests on held-out participants) and read it as the deciding prior.
     - Change M12 to `standard`, or justify a narrower claim that is not a novelty claim (for example, first held-out-participant test on ds006104, which is not an `ahead` rule).
     - Rewrite the Verdict sentence, the M12 section, the table row and the Appendix counts. Run and store the full-text pattern with a recall sample in the audit.
     - Fix the LinkedIn line to match.

2. **major. The M12 state-of-the-art cell reports a different task and metric.**
   - Text at fault (table, M12): "21.474% balanced accuracy, five heard vowels, held-out participants, same data [[3]]".
   - Evidence: the target reports an 11-class phoneme-level error on CVC words. Li and Tao report five-vowel balanced accuracy on control CV trials. Li and Tao state themselves: "Differences in conditions, labels, validation units, and metrics preclude direct numerical comparison." (Discussion; notes l3).
   - Fix: set the cell to "–". Keep Li and Tao in the prose as a [concurrent] held-out-participant result on the same recordings. The prose can also name the [concurrent] Olivares and Schettini [[12]] result, where leave-one-subject-out stays at chance (33.08%).

3. **major. The review states as fact which model the permutation control used, but the paper does not say.**
   - Text at fault (Verdict): "The permutation control cited as confirmation came out null (Table 11) and was run on logistic regression, not CIPHER." The bullet "The permutation used logistic regression" and linkedin.txt ("ran on logistic regression, not CIPHER") say the same.
   - Evidence: Sec. 4 names logistic regression only for the masking control: "(i) masking the early auditory window (0–200 ms) in pooled-feature NULL-only LR decoding, and (ii) block-aware label permutation within TMS blocks". The model behind Table 11 is not named. Its true accuracies (ERP 0.117, DDA 0.180 on phoneme identity) match neither the pooled LR in Table 8 (0.104, 0.129) nor CIPHER (Table 5). Notes t17 supports only the masking control.
   - Fix: "The permutation control cited as confirmation came out null (p 0.529 to 0.882, Table 11), and the paper does not say which model it tested; its accuracies match neither CIPHER nor the pooled-feature controls of Table 8." Add this as a question for the authors and correct the LinkedIn line.

4. **minor. A guessing baseline is stated as fact although it depends on what the model can know.**
   - Text at fault: "so pseudoword errors (0.772 to 0.780) sit at guessing level" (Verdict); "the frame-aware level is about 0.77".
   - Evidence: the classifier is an 11-way head trained with inverse-frequency weighting and a balanced sampler (Sec. 3.4). Whether it can exploit the position frame (4 consonants in CVC slots, 5 vowels) is open, and the review itself puts that question to the author (Question 2). The 0.767 figure is a baseline that a position-aware guesser would reach, so it is an inference.
   - Fix: "a guess that knows the item frame would err on about 0.77 of phonemes<!--calc-->, which the pseudoword errors (0.772 to 0.780) do not beat".

5. **minor. The Sec. 2.2 statement is presented as false, but the cited prior does not contradict it.**
   - Text at fault: "Sec. 2.2 says DDA 'has not been systematically compared against ERPs for speech decoding'; the dataset's authors used DDA on this experiment in 2021 and 2024".
   - Evidence: Comstock et al. 2021 compares DDA with CNNs conceptually (Sec. II) and reports DDA-only classification. It does not compare DDA with ERP features. The author's sentence is literally correct. What the author omits is that DDA had already been used on these recordings.
   - Fix: "Sec. 2.2 frames DDA for speech as untested against ERPs, but omits that the dataset's authors had already decoded these recordings with DDA [[2]], [[4]]; the new ERP comparison ends in a tie."

6. **minor. The M06 verdict rests on results and uses a different setting boundary from M12.**
   - Text at fault: the M06 section shows "none of the 7 uses a Transformer or Conformer" and then concludes "Verdict: standard" from Table 5 and Table 9 results.
   - Evidence: rules.txt says "Judge the protocol, not results" and asks for one setting definition across slots. Under the narrow population, 0 of 7 would meet design rule (a) for `ahead`. Under the any-signal precedent rule, `standard` is right because the target itself cites EEG Conformer (Song et al. 2023) and Transformer EEG decoders. The same boundary choice then also decides finding 1.
   - Fix: base M06 `standard` on the precedents (EEG Conformer 2023, Transformers in EEG speech decoding). Keep the Table 5 shortfall as supporting evidence, not as the reason. State the boundary once and apply it to both slots.

7. **minor. The SE ablation is selectively cited.**
   - Text at fault: "removing SE changes accuracy by -0.0001 (Table 9)".
   - Evidence: the author's SE claim rests on Table 12, where removing SE costs ERP manner -0.069 and DDA place -0.042. On phoneme identity it costs DDA -0.003, and Table 9 also shows DDA -0.0001.
   - Fix: "removing SE leaves 11-class accuracy unchanged (-0.0001 and -0.003, Tables 9 and 12); its larger effects are on binary tasks that the acoustic baseline already solves (Table 3)."

8. **minor. The prior's result is overstated.**
   - Text at fault: "above 71% per consonant in a four-way task [[2]]" (Verdict; also in verdict.json `basis`).
   - Evidence: Comstock 2021 Sec. V: ">71% correct for each phoneme in at least one of the three conditions", with a best channel that depends on the subject (notes c4).
   - Fix: "above 71% per consonant in at least one of three stimulation conditions in a four-way task, with a participant-specific channel [[2]]".

9. **minor. One location is wrong.**
   - Text at fault: "'selected on 11-class Study 2 LOSO phoneme WER prior to evaluation' (Sec. 3.5)".
   - Evidence: the sentence is the last line of Sec. 3.4 (Training Procedure), just before the Sec. 3.5 heading. Notes t6 carries the same error.
   - Fix: change to "Sec. 3.4".

10. **minor. A citation omits the published version.**
    - Text at fault: ref 10, "de Zuazo ... *arXiv*, 2025."
    - Evidence: the arXiv page links the journal version, doi:10.1016/j.csl.2026.101939 (*Computer Speech & Language*, 2026).
    - Fix: add the journal version and keep "Prior" (arXiv v1 21 May 2025).

11. **minor. There are process notes in the JSON.**
    - Text at fault (`verification_status.open_items` in the review JSON): "Design counts are passage-level labels at the pattern match tier over 7 prior studies. The arXiv listing gives 22 Mar 2026 for v1 although the identifier is 2604; the window does not change with either month."
    - Evidence: writer_lessons forbids process notes in JSON fields, and "pattern match" is allowed only as the matched_tier label.
    - Fix: keep only the open question about the paper ("Whether Table 4 is restricted to unstimulated trials is not stated by the paper.").

12. **minor. A LinkedIn comparison lacks its metric and names the model ambiguously.**
    - Text at fault (linkedin.txt): "On its own matched split the Conformer is below EEGNet (0.155 vs 0.174)."
    - Evidence: EEG-Conformer is also a row in Table 5. The numbers are 11-class accuracy on 3 validation participants, NULL condition, ERP features.
    - Fix: "On its own matched split, CIPHER's 11-class accuracy is below EEGNet's (0.155 vs 0.174)." Apply findings 1, 3 and 4 to the LinkedIn lines as well.

Count: 12 findings (3 major, 9 minor).

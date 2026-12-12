Evaluator: a language model separate from the writer

# Evaluation: analysis-of-eeg-frequency-bands-for-envisioned-speech-recognition (wiki pid arxiv-2203.15250-eegbands)

Sources checked:
- the target, arXiv:2203.15250v1 (wiki sc_text.txt, all sections and Tables I-IV);
- Elwasify 2026 (doi-10.1038-s41598-026-39395-6);
- Trier 2026 (arxiv-2609.29820);
- Wang 2018 (pmc-5808334-alphaegg);
- Jahangiri and Sepulveda (pmc-6299054-highgammastage);
- Panachakel and Ganesan 2021 (doi-10.1109-access.2021.3116196);
- notes.json, claims.md, verdict.json, slots.json, the audits and linkedin.txt;
- Crossref records for 8 of the 9 DOIs (the Elwasify lookup failed; its DOI matches the wiki's PMC record).

The released code repository could not be opened from this session, so the code-derived numbers were checked by arithmetic.

Verified correct:
- the +0.11/-0.08/+0.52 deltas (Tables I-III, row All);
- 36,110 = 230 x 157 windows, and an overlap of 24 of 32 samples;
- 230 = 23 x 10 recordings (§ II);
- "11.8 to 13.3" points and "15 to 26" points;
- alpha 8-15 Hz in § I against 7-15 Hz in § III.A;
- Elwasify 99.40/99.17/99.29% and NetTraST 97.3/97.2/96.6%;
- Trier's alpha alone at 46.67% ranked first, and the closed-eyes remark;
- Panachakel's alpha band lowest;
- every DOI, title, venue and year that could be checked;
- the [concurrent] and [later] labels.

check_review.py gives 0 FAIL and 1 WARN (read budget 10/8), body 6,984 characters. There are no pipeline words before the Appendix, and `short` has no slot codes.

## Findings

1. **major. The standing "below the best" is wrong on one task and compares across scorers.**
   - Text at fault: Verdict sentence 1, "were below the best earlier result ... 90.1%, 85.1% and 89.4% for the CNN-LSTM with majority vote"; `standing.at_publication` "below the best"; `short`; and in M06, "against that paper's CNN-LSTM without majority vote (87.1% on characters) the gain is 0.2 points".
   - Evidence: in Table IV the paper's digits score is 85.9% against 85.1% (`standing.basis` itself says 0.8 above). Majority vote is a different scorer from per-window accuracy. Against the per-window CNN+LSTM row (87.1/82.8/86.6) the target is ahead on all three tasks by 0.2/3.1/0.9 points, and M06 quotes only the smallest of these. The unfiltered input already reaches 87.35/85.82/86.99%, so the lead comes from the reimplementation, not the band stop.
   - Fix: replace "below the best" with a mixed standing. Per window, the paper was above the earlier per-window results on all three tasks. Against the majority-vote scores it was below on characters and objects and 0.8 above on digits<!--calc-->. Give all three gains in M06 and say that the unfiltered input already carries them. Update `short`, `standing`, `position`, `expert_take_*` and linkedin.txt to match.

2. **major. M12 "standard" rests on a 1-of-1 count in a narrower setting than M06.**
   - Text at fault: "Verdict: standard, as the practice of its time on these recordings"; the table cell "Windowed share held out, unit not stated (1)"; the Appendix line "1 of 1 classified ... 3 unclassified".
   - Evidence: the M12 section is allowed, because it names the conclusions it undoes. The verdict is the problem. M06 uses a 26-study imagined-speech population, while M12 uses only the 4 studies on these recordings and gives no reason for the narrower boundary. The rules ask for one setting across slots. A denominator of 1 cannot establish what the field usually did. In the M06 population, Chengaiyan 2020 trains on three participants and tests on three others (notes p2), and Jahangiri classifies whole trials.
   - Fix: classify the 18 decoders in the M06 population by test unit (window, trial or participant) and report it as n of 18. If at least 3 keep test trials or participants out of training, M12 is `behind`. Name Chengaiyan [5], which was read, and say how the rule is met. Otherwise, justify the narrower boundary in the Appendix and drop "practice of its time".

3. **minor. Trier is said to "contradict" the band claim, which overreaches.**
   - Text at fault: the Verdict's alpha sentence and M12's "the direction contradicts".
   - Evidence: Trier classifies the three coarse categories from band power with trial-level majority voting. The target ranks ten items within each category. The categories were recorded as separate blocks with eyes closed, and Trier itself writes "potentially reflecting the closed-eyes imagination task".
   - Fix: word this as an inference and name the difference in task.

4. **minor. The M12 state of the art is not the cited study's best figure.**
   - Evidence: 49.03% is Trier's full-band result. A band subset reaches 52.83 ± 4.64%, but that subset was chosen on the same folds. Separately, Elwasify reports 78.86% on 30 classes with leave-one-subject-out and calibration on the held-out participant; that falls outside the stated condition but is not mentioned.
   - Fix: add both figures, each with its condition.

5. **minor. "Within the noise of one seed" has no number behind it.**
   - Evidence: Elwasify reports a five-seed 95% CI of ±0.26-0.48 points on this kind of split. The +0.11 and -0.08 changes fall inside that; the +0.52 on objects does not.
   - Fix: cite that spread [4] and say that +0.52 is just outside it.

6. **minor. "Same split" for Elwasify is not exact.**
   - Evidence: Elwasify uses a stratified 90:10 split, five seeds and ICA-assisted filtering; the target uses 80:20 and one seed.
   - Fix: write "a random split of the same overlapping windows (90:10, five seeds)".

7. **minor. "fed to the CNN-LSTM of Kumar and Scheme" is an inference stated as fact.**
   - Evidence: the target cites [11] only for the windowing (§ III.A) and for Table IV, and there is no text of Kumar and Scheme in the sources.
   - Fix: write "a 1D-CNN-LSTM on Kumar and Scheme's windowing".

8. **minor. Wang 2018 is called "the task closest to this one" and "the reverse of this paper's ranking", which overreaches.**
   - Evidence: Wang decodes letters from phase 180-380 ms after a letter appears on screen, with eyes open. That is a viewing task and sits on the boundary of the perception exclusion.
   - Fix: drop both phrases, or say "in a viewing task". The M06 `standard` verdict still stands on Chengaiyan and Jahangiri.

9. **minor. Per-band priors are left unclassified, and the year label is inconsistent.**
   - Evidence: Jahangiri and Sepulveda's EMBC 2017 paper is titled "The contribution of different frequency bands in class separability of covert speech tasks" and is cited in [6], yet it is left unclassified. Panachakel cites Koizumi et al. and the authors' own earlier imagined-phoneme work for the same per-band trend. The Appendix says "Jahangiri 2018" while the reference says 2019; the paper was online on 2018-12-18 in volume 43 (2019).
   - Fix: classify the 2017 paper as per-band (4 of 19) and make the year label consistent.

10. **minor. linkedin.txt repeats the standing error and changes the noise claim.**
   - Text at fault: "were below the best earlier result ... (90.1%, 85.1% and 89.4%)" and "less than the spread visible in the paper's own tables".
   - Evidence: the 15-26-point differences between conditions are not run-to-run spread.
   - Fix: align it with findings 1 and 5.

Count: 10 findings (2 major, 8 minor).

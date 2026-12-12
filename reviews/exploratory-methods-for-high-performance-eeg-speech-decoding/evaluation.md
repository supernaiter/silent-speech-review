Evaluator: a language model separate from the writer

# Evaluation: exploratory-methods-for-high-performance-eeg-speech-decoding (doi-10.1101-2021.11.16.468876)

Version check: the source text in the paper's folder is the target preprint itself (bioRxiv, "this version posted November 19, 2021"). It is a separate work from Comstock et al. 2024, *Brain Sciences* 14:895. That paper cites the preprint as its ref. 59, adds a 2021 cohort and runs behavioural and Bayesian analyses. It is also separate from Carvalho et al. 2024, *Front. Hum. Neurosci.* 18:1398065, "Decoding imagined speech with delay differential analysis", which uses imagined speech from public datasets. No merge is needed.

Gates rerun by the evaluator: check_review.py gives 0 FAIL and 0 WARN, with a body of 6,913 characters. All seven DOIs match their titles in Crossref, and the venues and years are right. The prior, concurrent and later labels are right for a first-public date of 2021-11-16/19: Mahmud is Aug 2020 (prior), Moreira is Nov 2022 (later) and Li & Tao is 2026 (later).

Checked and correct:
- 4392 classifiers and the 56/24 subsampling (Sec. V).
- "tested this model on all available data", so Fig. 3 is in-sample.
- The authors' own caveats, quoted exactly and credited to them: "cannot state with certainty…" and "sham condition also performs well…".
- "good evidence" (Sec. VI).
- The 35 ms window starting 50 ms after the last pulse.
- Saha's 53.36% on 11 imagined tokens and Moses' 47% on 50 words.
- Chance levels of 25% and 2%.
- Yi's AUC of 0.729 with held-out test trials, and Li & Tao's 21.474% against 20% chance.
- The `short` line has no slot codes.

## Findings

1. **Major: M05 `ahead` by design is not earned.**
   - Text at fault: "Recording under TMS (M05) is ahead by design, absent from all 14 earlier heard-speech decoders (Appendix), but its benefit is not shown". The same claim is in the M05 section ("M05 is ahead by design (0 of 14, Appendix)"), in the table row and in slots.json M05 `verdict: ahead`.
   - Evidence: being absent from 14 priors shows only that the design is new, not that it is better. The writer lessons say "A novel component shown once is 'standard'", and rules.txt requires repetition for `ahead`. The review itself says the benefit is not shown. The authors "cannot state with certainty whether the hypotheses regarding TMS target/phoneme pairs are upheld" (Sec. V), and there is no TMS-against-sham test. Later tests are weak or null:
     - Brain Sciences 2024 finds "weak to moderate evidence".
     - CIPHER 2026 (arXiv:2604.02362) tests decoding accuracy across conditions on this paradigm's released data and finds no significant difference (Table 7: ERP bilabial p=0.530, ERP alveolar p=0.114, DDA bilabial p=0.068, DDA alveolar p=0.626).
   - The review is also inconsistent with itself: M06, which is equally new and equally untested, is judged `standard`.
   - Fix: set M05 to `standard`, described as "new to heard-speech decoding, benefit not shown". Drop "ahead by design" from the Verdict, the M05 section, the table and slots.json. Keep the 0-of-14 count as a statement that the design is new.

2. **Major: the M06 state-of-the-art absence claim is false.**
   - Text at fault: "no study in the population, through 2026, compares these features with ERP or spectral features on the same heard-speech trials (Appendix)".
   - Evidence: CIPHER (Madishetty 2026, arXiv:2604.02362; in the collection as arxiv-2604.02362-cipher, and listed in the M05 audit candidates as excluded "later") runs a "dual-pathway model using (i) ERP features and (ii) broadband DDA coefficients" on OpenNeuro ds006104. That dataset is this group's TMS paradigm, released through [8]. On the 11-class CVC task under Study-2 leave-one-subject-out, it reports "real-word WER: ERP 0.671± 0.080, DDA 0.688± 0.096", so DDA is no better than ERP features on the same splits.
   - Fix: name CIPHER as [later] in M06 "State of the art", fill the M06 state-of-the-art cell with that matched comparison, and delete the absence claim. This also strengthens the review's point that DDA's advantage is argued rather than measured.

3. **Major: the M05 state-of-the-art line misses a later test and a design confound.**
   - Text at fault: "the only later test is the group's 2024 reanalysis of this paradigm … no other decoder in the population stimulates (Appendix)".
   - Evidence: CIPHER decodes the TMS recordings of the same paradigm and tests the effect of condition (non-significant; see finding 1). It also labels the binary articulatory results "confound-vulnerable (acoustic onset separability and TMS-target blocking)". The dataset report and Brain Sciences say one TMS target was stimulated per run ("One target was stimulated per run (counterbalanced across participants)"), so lip/tongue condition is confounded with run. This bears directly on the Fig. 6 "suppression of /d/ … /b/" claim.
   - "Reanalysis" is also loose. Brain Sciences covers a 2019 and a new 2021 cohort ("16 participants over two cohorts" in the writer's own audit note). The target's cohort is the 2019 one.
   - Fix: change the line to "two later tests: the group's 2024 follow-up on the 2019 and 2021 cohorts (weak to moderate Bayesian evidence) [4] and an independent 2026 rerun on the released data (no significant TMS-condition effect) [CIPHER, later]". Add the run-blocking confound to "Where the claims outrun the evidence".

4. **Major: M12 "undoes the headline" rests on a selection step the paper does not state, and the stated selection cannot produce the headline.**
   - Text at fault: "the later figures report the best of 61 channels and of three conditions without a chance test" (Verdict). Also "then report the best of 61 channels per participant" (M12) and "Evaluation (M12) is behind and undoes the headline".
   - Evidence: the paper states that it tested "on the leave-out data from each channel separately" (Sec. V, Fig. 4). Fig. 6 shows per-channel results. For the generalized model it says only that "the best channel location depends on the subject", without saying on which trials the channel was chosen. "Best of 61 channels" chosen on test results is therefore the writer's inference, and the review's own question ("was it chosen on leave-out trials?") admits as much.
   - Best-of-three conditions is in the source ("in at least one of the three conditions"), but it cannot by itself turn chance into 70%. For a balanced 4-way classifier with 20 trials, P(≥14 correct) ≈ 3×10⁻⁵ per cell and ≈ 9×10⁻⁵ for the best of three <!--calc-->.
   - What the source does support:
     - The in-sample Fig. 3 undoes the named conclusion "DDA can achieve essentially perfect classification" and "perfect separation could be found with just one EEG channel" (Sec. V).
     - The reported per-phoneme figure is a per-class hit rate from an argmax over one-against-all classifiers. Taking the best condition per phoneme rewards conditions biased toward that phoneme. This is an inference and must be worded as one.
   - The ≥3 rule for `behind` is met: Yi 2017, Brandmeyer 2013 and Mahmud 2020 were read, and their held-out procedures are confirmed in their texts ("remaining test set of 50 trials per each stimulus"; nested folds "with the participant whose data was used for the test set being excluded"; "predicting the unseen test data").
   - Fix: keep `behind`, but anchor the undone conclusion on the Sec. V "essentially perfect classification" claim. Say the leave-out 70-100% is "weakened, not shown to be above chance". Word channel selection as an open question, not a fact.

5. **Minor: one sentence describes only the individual-model selection.**
   - Text at fault: "The leave-out analyses select on 5 trials of one channel plus 5 of a neighbour".
   - Evidence: only the individual-model leave-out analysis does this. The generalized model, which carries the headline, "selected on 10 trials from each condition across channels and subjects" (Sec. V).
   - Fix: describe both selections separately.

6. **Minor: Yi 2017 is described loosely and compared across metrics.**
   - Text at fault: "the closest earlier single-trial decoder of four heard speech sounds reached a mean AUC of 0.729" (Verdict), and "the closest in task [2] with a far lower figure" (M12).
   - Evidence: Yi's four classes are two vowels ([æ], [u]) by two speakers. The vowel-only decoder reaches AUC 0.668. The 0.729 is a one-versus-all AUC averaged over the four stimuli, with chance at 0.50. The recording is a one-channel FFR with 950 training trials per stimulus. "Far lower figure" sets an AUC against percent accuracy, which rules.txt bans.
   - Fix: "four heard vowel stimuli (two vowels by two talkers)". Drop "with a far lower figure", or state that the metrics differ.

7. **Minor: the M12 state-of-the-art cell and the "today" standing do not match the task, and the review omits that Li & Tao use this experiment.**
   - Text at fault: the M12 cell "Five heard vowels, unseen listeners: 21.474%, chance 20%", and verdict.json `standing.today`.
   - Evidence: Li & Tao decode five vowels across subjects (leave-one-subject-out) from control-condition trials only. They use Study 2 (the 2021 cohort) of OpenNeuro ds006104, which is this group's own paradigm ("The original pilot emphasized TMS-related decoding effects [6]"). The target decodes four consonants within subject, with TMS. The format rule allows state-of-the-art cells only for the same task and condition. The numbers are quoted correctly.
   - Fix: set the M12 cell to "–". In the text, keep Li & Tao as the later independent rerun on the same experiment's released data, giving near-chance cross-subject vowel decoding with no correction-surviving result. That is a stronger point than presenting it as a generic benchmark.

8. **Minor: the group's own later DDA comparison is not mentioned.**
   - Evidence: Carvalho et al. 2024 (*Front. Hum. Neurosci.* 18:1398065) evaluates DDA against "all publicly available deep learning methods" on two public imagined-speech datasets. It is distinct from the target (imagined speech, not heard), but it is the group's own later test of the M06 and M13 claims (sparsity, speed).
   - Fix: cite it as [later] in M06, outside the heard-speech population, or say why it is excluded.

8 findings, 4 major.

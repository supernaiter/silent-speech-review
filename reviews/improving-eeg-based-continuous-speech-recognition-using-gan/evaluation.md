Evaluator: a language model separate from the writer

Evaluation of the review of arXiv:2006.01260 (wiki pid arxiv-2006.01260-eeggan). Source checked: the wiki text of the target (v1, 2020-05-29); the wiki texts of arXiv:1911.11610 (v6), 2006.02902, 2001.00501, 2006.01261, 1912.07730, 1908.05743, Brain2Char and Makin et al. at the quoted passages. arXiv dates come from the arXiv API and abstract pages.

## Findings

1. **Major: arXiv:1911.11610 is prior work, not [concurrent].**
   Text at fault: "six months earlier, the only earlier result on these data [[2]] [concurrent]" (Verdict), "[concurrent]" on reference 2, refs.json `"timing": "concurrent"`, verdict.json `prior_best` "… [concurrent]; no result first public more than six months earlier on these data", and the Appendix/audit cutoff "prior = first public before 2019-11, [concurrent] 2019-11 to 2020-11".
   Evidence: arXiv:1911.11610 v1 was submitted 2019-11-24 16:00 UTC. v2 to v6 followed between 2019-11-30 and 2019-12-24, all before the target. The target's v1 is dated 2020-05-29. Six months before that is 2019-11-29, so 1911.11610 lies outside the ±6-month window, by five days. The writer's month-level cutoff ("before 2019-11") is wrong. The audit's own `read_fulltext` lists 1911.11610 (and Makin) with role "prior", which contradicts the body labels.
   Fix:
   - Set the cutoff to "prior = first public before 2019-11-29".
   - Relabel ref 2 as prior in the md, refs.json, row.json and verdict.json.
   - Write `prior_best` as the best prior value (see finding 3).
   - Recount the population: 12 prior studies and 8 [concurrent].
   - Recheck any other candidate dated 2019-11.

2. **Major: M06 "ahead, by design" fails against the prior 1911.11610.**
   Text at fault:
   - "none of 11 earlier neural sentence decoders takes its input from a separately trained network (Appendix)"
   - "The one earlier departure from the usual design, Brain2Char …"
   - "None of the 11 prior decoders takes recognizer features from an adversarially trained network …, so the design is new"
   - slots M06 `verdict: ahead`, `n: 11`, `matched: 10`; Appendix "(c) in 0".

   Evidence from 1911.11610:
   - It initialises the encoder's GRU layers "with weights of a RNN trained to predict concatenation of acoustic and articulatory features from EEG features" (Sec. I, Sec. II). That is a separately trained regression network, and the writer's own category (c) lists "regression … pre-training".
   - Its Data set A variant adds "a couple of GRU layers taken from a pre-trained MFCC + articulatory to text ASR model". These layers "were frozen during training", and their output feeds the TCN (text after Table II, giving 85.33% at 30 unique sentences). So the recognizer's TCN takes its input from frozen layers of a separately trained network with another objective.
   - The target itself says its generator "is very similar to the encoder part of the CTC ASR model described in [1]" (Sec. 2).

   What remains new before 2019-11-29 is only the adversarial objective with two-sentence label conditioning. That component is shown once, with no repeated runs, and it loses to its own prior on 5 of 12 test sets.
   Fix:
   - Count 1911.11610 as a prior departure, under (b) or (c) with a stated reason: 10 of 12 prior studies use (a), 2 use (b)/(c).
   - Drop "takes its input from a separately trained network" as the novelty claim.
   - Either narrow the verdict to the adversarial objective, naming 1911.11610 as the closest prior and stating the boundary, or, following the lesson that a novel component shown once is standard, set M06 to standard.
   - Update `short` ("GAN-made features are new") to match.

3. **Major: standing anchor. The best prior on data set A at full vocabulary is 85.33%, not 87.7%.**
   Text at fault: "level with the 87.7% and 84.9% … the only earlier result on these data"; verdict.json `prior_best` "87.7% and 84.9%".
   Evidence: 1911.11610 reports 85.33% WER for 30 unique test sentences on data set A with the frozen-GRU variant (same paper, same split). This is its best data set A value at full vocabulary. Against it the target's 85.01% is ahead by 0.32 points<!--calc-->. Against 84.9% on data set B it is ahead by 0.55<!--calc-->.
   "Level with the best" is then defensible: the margins are under 1 point, from one table with no repeated runs. The review mentions 85.33 only later, in M06.
   Data set B also has earlier results under a different split. 1911.11610 Sec. IV says data set B "was the data set A used by authors in [2]" (EUSIPCO 2019), trained on the first 8 subjects. So "the only earlier result on these data" should read "the only earlier result under this split".
   Fix: name 85.33% (A) and 84.9% (B) as prior best, labelled prior. Keep "level with the best". Bound "only earlier result" to the random 80/20 split.

4. **Minor: the tally and margins are correct.**
   Checked against target Tables 1-2 and 1911.11610 Tables I-II:
   - The target is lower than the comparator at A84, A126, B60, B120 and B180, which makes 5 lower and 7 higher.
   - Largest loss: 3.34 points (A105: 80.88 vs 77.54).
   - Full-vocabulary margins: 2.69 and 0.55.
   - Gap to the frozen variant: 0.32.
   - Gap to the VAE: 0.13 (84.35 vs 84.22).
   - The 102 vs 108 pool counts are correct. 102 = 42 (A: 21 recordings per sentence × 2) + 60 (B: 30 × 2), from 1911.11610's test counts at 20%, so "all 102 recordings" is supported<!--calc-->.
   No fix needed, except relabelling the comparator per finding 1, both in "Against the [concurrent] comparator …" (M06) and in "the [concurrent] Makin et al.". Makin's label is fine; it was published online 2020-03-30.

5. **Minor: the VAE label and the state-of-the-art cell are correct.**
   arXiv:2006.02902 v1 is 2020-06-01, three days after the target, so [concurrent] is right. 84.22% (data set B, 180 test sentences) matches its Table 2. Same task, data and split, so the cell is acceptable as "today".
   Worth one clause: the VAE also beats the target by more than 4 points at B120 (74.48 vs 79.00) and B150 (78.15 vs 84.62)<!--calc-->, so it is the stronger [concurrent] result across data set B, not only by 0.13 at full vocabulary.

6. **Minor: "copied" is stated as fact. It is an inference.**
   Text at fault: "the baseline column is copied from [[2]] rather than rerun" (Verdict, verdict.json, row.json) and "a copied baseline" in `short` and M12.
   Evidence: all 12 baseline values equal 1911.11610's random-weight column exactly (A: 82.93 … 103; B: 82.63 … 85.39). That strongly supports the claim. But the target says "We performed continuous speech recognition using the raw EEG features of dimension 30 (baseline)" (Sec. 3) and "For baseline results we use 30 dimensional EEG features with CTC encoder with random weights" (Sec. 7). The review's own question "Were the baseline values rerun, or taken from the earlier paper" shows the point is open.
   Fix: write "equals, value for value in all 12 rows, the random-initialisation column of [[2]], so it was evidently not rerun<!--calc-->", and cite the authors' Sec. 3 statement.

7. **Minor: the test-leakage claim is worded correctly but should cite order and wording.**
   Sec. 4 describes the GAN pool ("combined EEG data for first two unique sentences … 102 EEG recording examples") before, and separately from, the 80/20 split, which is stated "for each data set" for the recognition experiments. The review's "no stated exclusion of the test split" and "about a fifth … would be test recordings<!--calc-->" are fair inferences.
   Fix: none beyond keeping "would".

8. **Minor: "one run each" is inferred.**
   The paper reports no seeds or repeats; it never says one run. Write "no repeated runs reported" in the Verdict and M12.

9. **Minor: the language-model effect is paraphrased beyond the source.**
   Text: "Removing the language model raised error rates by about 5 to 10 points". The source says "roughly around 5 to 10 % increase in error rates for most of the experiments", which is ambiguous between points and percent.
   Fix: quote it, or write "by roughly 5 to 10 % for most experiments, by the authors' account".

10. **Minor: "Every test sentence also occurs in training" is an inference.**
    The split is random by recording over 30 prompts with 21 to 30 recordings each, so overlap is near certain, but the paper does not state it.
    Fix: mark it <!--calc--> or write "almost surely".

11. **Minor: the authors' claim should be quoted in full.**
    "The claim of superior performance over the baseline in every case (Sec. 7)" paraphrases. Quote: "always resulted in superior performance compared to baseline".

12. **Minor: the group's other 2019–2020 recognizers are handled correctly. No change.**
    1908.05743 (2019-08, prior) and the EUSIPCO 2019 recognizer are prior (a). 1912.07730 (2019-12-16), 2001.00501 (2019-12-31), 2002.03851, 2006.01261 (2020-05-29) and 2006.02902 are [concurrent] and listed.
    The transformer paper (2001.00501) uses data sets A and B, but with a 10% test split. Its full-vocabulary WERs are worse (for example 96.8% on A), so it is not a stronger comparator.

13. **Minor: length.**
    The body is about 6,930 characters, close to the 7,000 limit. The fixes for findings 1-3 must replace text, not add it. For example, shorten the "Where the claims outrun" bullets.

14. **Format and citations are correct. No fix needed.**
    - No banned or pipeline words before the Appendix. English only. `short` has no slot codes.
    - Quotes checked in source: "only used at training time" (Brain2Char), "extremely difficult to train" (target Sec. 2), the Makin auxiliary-penalty passage, and the 1911.11610 initialisation sentence in the audit.
    - DOIs and venues checked: 10.3389/fnins.2015.00217, 10.1038/s41467-019-10994-4, 10.1088/1741-2552/abc742 (J. Neural Eng. 17(6) 066015, arXiv:1909.01401 of 2019-09-03, prior) and 10.1038/s41593-020-0608-8 (Nat. Neurosci. 23(4) 575-582). The arXiv DOIs match their titles.

Count: 14 findings, 3 major (1, 2, 3) and 11 minor.

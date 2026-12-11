Evaluator: a language model separate from the writer

Scope: from-pronounced-to-imagined-improving-speech-decoding-with-multi-condition-eeg-data.md, verdict.json, .slots.json, .json, M03 audit, claims.md, plan.json, checked against the target source text (doi-10.3389-fninf.2025.1583428/source/text.txt, Frontiers version of record, published 2025-06-27 per Crossref), arxiv-2107-07064-dal (v1), isca-bras24-articeeg, arxiv-2502-04132-covtr, and the population members' source texts.

Version check: the target source is the Frontiers article itself (title, volume 19, article 1583428 match Crossref). Pass.

## Findings

1. **major: The headline compares gains across different datasets and models, and contradicts the M03 section.**
   Text at fault (Verdict, verdict.json `position`, `short`): "its result is weaker than the closest prior: adding each participant's overt EEG to EEGNet training moved five-word accuracy from 30.40% to 31.68% ... where the earlier four-word study [[2]] saw the same network fall from 34.13% to 33.65% ... and only a purpose-built autoencoder gain 7.42 points"; `short`: "below an earlier 7.42-point gain".
   Evidence: the review itself says there is no shared measure (different data, 5 vs 4 classes). On the one matched arm (EEGNet with and without overt EEG), the target's result is the better one: +1.28 points (not significant) five-class and significant gains in 4 of 10 binary pairs, against a 0.48-point loss in Lee et al. (Table 1: 34.13 to 33.65). The 7.42-point gain is from a different model on different data. The M03 section says the binary gains are "positive EEGNet evidence the earlier study lacked", which contradicts "weaker".
   Fix: drop "weaker than the closest prior" and "below an earlier 7.42-point gain". State that no number is shared; on the matched EEGNet arm the target reports a small non-significant five-class gain and significant binary gains where the earlier study reported a loss; the larger earlier gain came from a transfer-specific autoencoder on other data.

2. **major: The design count "8 of 36 ... put overt data into imagined training" includes at least three misclassified studies and misses a cited prior of the same design.**
   Text at fault: Verdict "8 of 36 earlier studies that record both conditions already did it, 6 of them with scalp EEG"; M03 "8 put overt data into imagined training"; Appendix design list; .json `design_counts`.
   Evidence:
   - pmc-9268757-eeg-cnn-imagined (Sensors 2022): "Our goal was to identify the imagined speech, so in this paper, we only used the signals corresponding to the 5 s state of imaginary speaking." The keyword match comes from its related-work table describing Sun and Qin's NES-B/NES-G models. This is an imagined-only design.
   - doi-10.3389-fnins.2020.00290 and isca-dash20_interspeech (Dash et al., MEG): imagined and spoken phrases are decoded separately; the transfer is from ImageNet pretraining, not from overt data. Neither puts overt data into imagined training.
   - Missing: Sun and Qin, "Neural Networks based EEG-Speech Models", arXiv:1612.05369 (2016), cited in pmc-9268757 as [8]. Its NES-B and NES-G models add spoken-speech EEG to imagined phoneme classification on scalp EEG, which is exactly the target's design. It has no record in the collection and should be counted by citation, as Rekrut et al. 2022 was.
   - Confirmed members (source checked): arxiv-2011.02195 (Sharon and Murthy 2020, articulation-phase EEG in CorrNet training, about 3-point gain), arxiv-2107-07064-dal, arxiv-2301-07173-neurotalk (spoken-EEG model fine-tuned on imagined EEG), arxiv-2312.05814 (CSP filters shared between spoken and imagined EEG), isca-bras24-articeeg.
   On these checks the design reads about 6 of 36 (5 with records plus Sun and Qin by citation, all scalp EEG). Imagined-only rises to about 21 or 22, with one study added by citation the denominator goes to 37, and the MEG remark has to go. The verdict "standard" still holds because there are several scalp-EEG priors, including Lee et al. testing the same EEGNet arm. However, the count as printed is not a design count: it is an unchecked keyword tier presented as "already did it".
   Fix: reclassify the three studies, add Sun and Qin 2016 by citation, and recompute all M03 counts, denominators and the slots.json `matched` value. Because the remaining tier is still keyword-based, word the body as "keyword matches suggest" or check each member and mark the tier as checked.

3. **minor: The training-trial confound is correct, but it is stated without the counter-evidence in the paper and without crediting the authors.**
   Text at fault: "so the 74.16% against 68.99% on si–comida (Sec. 3.2.1) is not attributable to overt speech rather than to more trials"; Verdict "Those gains are not separated from a plain increase in training trials".
   Evidence: the arithmetic is right. Each pair has 40 trials per word per condition (Sec. 2.2), so the imagined-only model trains on 64 trials and the mixed model on 64 + 80 = 144 (Sec. 2.6, Table 1). Two other scenarios bear on the confound, though neither holds the total fixed. The multi-subject scenario adds far more overt trials (all participants) and did not help (Sec. 3.2.1, Sec. 4). Overt-only training (80 trials, more than 64) stays below threshold. The authors also list "the need for more data to improve classification" as a main limitation (Sec. 4).
   Fix: keep the confound and word it as an inference ("cannot be separated from"). Add one clause noting that the larger multi-subject overt set did not help, so size alone is not shown to carry the gain either, and credit the authors' own data-size limitation.

4. **minor: The α = 0.01 versus p < 0.05 claim is accurate, but the two thresholds should be told apart.**
   Evidence: Sec. 2.8.1 says "The test was conducted with a significance level of α = 0.01", while Sec. 3.2.1, Sec. 3.2.2, Sec. 3.2.3 and the Fig. 6 caption report p < 0.05. The chance thresholds are separately set at α = 0.05 (binoinv: 58.75% and 24.50%; the 64.10% and 26.05% lines are the empirical 95th percentiles). The review's "Significance criteria disagree" is right for the Wilcoxon tests.
   Fix: optionally add that the chance thresholds are at 0.05 by design, so the conflict concerns only the Wilcoxon comparisons. Mark the review's own "3.22-point" (70.80 − 67.58) with <!--calc-->.

5. **minor: The Bras et al. comparison overstates the match.**
   Text at fault: "The pooling of other participants' overt data did not help, which repeats the speaker-independent null result of [[3]]"; next-steps "the condition under which [[3]] saw no gain".
   Evidence: Bras et al. pool all speakers' imagined and articulated vowel EEG in a speaker-independent 80/20 split (5 classes, chance 20%, baseline 24.8%). The target's multi-subject scenario trains on the target participant's own imagined data plus others' overt data and tests within participant (Table 1: "All evaluations were subject-dependent"). The protocols differ, and the multi-subject null is the authors' own statement (Sec. 4).
   Fix: "is consistent with" in place of "repeats", and name the protocol difference. In the next-steps bullet, note that the target never ran a held-out-participant test.

6. **minor: Rekrut et al. 2022 is used as evidence without source text, and it is not attributed to the target's account.**
   Text at fault: "[[5]] found no significant gain from overt-only training on scalp EEG".
   Evidence: there is no record in the collection. The claim matches the target's description (Sec. 4: "no significant improvements were found when using only overt speech data for training ... employing CSP-based features and a random forest classifier").
   Fix: "according to the target's account (Sec. 4), [[5]] found ...".

7. **minor: A same-group prior is missing, and the audit misstates it.**
   Text at fault (audit `same_group_priors`): "no earlier record of the group records an overt condition".
   Evidence: Sec. 2.2 states that "the overt speech data were previously used in another study for word decoding ... (Alonso-Vázquez et al., 2023b)". This is a same-group earlier paper on the same recordings. It is outside the inclusion rule (no imagined decoder) but should be named as a same-group prior and excluded with a reason.
   Fix: name Alonso-Vázquez et al. 2023b as an excluded same-group prior (overt-only decoding of the same dataset).

8. **minor: Reference [4] gives the wrong venue.**
   Text at fault: "*arXiv*, 2025. arXiv:2502.04132".
   Evidence: Crossref lists the paper in ICASSP 2025, doi:10.1109/ICASSP49660.2025.10888880 (issued 2025-04). The arXiv v1 date is 2025-02-06. The [concurrent] label is correct either way.
   Fix: add the ICASSP 2025 venue and DOI, keeping the arXiv id.

9. **minor: Reference [2] needs its relation to ToiNET stated carefully.**
   Text at fault: "published as ToiNET, IEEE SMC 2023, doi 10.1109/SMC53992.2023.10394004".
   Evidence: the DOI resolves to "TOINet: Transfer Learning from Overt Speech- to Imagined Speech-Based EEG Signals with Convolutional Autoencoder", SMC 2023, pp. 4441-4446. It has four authors (Lee, Kim, Han, Lee), against three for the arXiv DAL paper. The target's 7.42% figure matches the DAL numbers. The DOI and title match.
   Fix: "later version: ... (four authors, pp. 4441-4446)". Otherwise acceptable.

10. **minor: verification_status contains process notes.**
    Text at fault (.json `verification_status.reading`): "Target read in all sections, Table 1 and figure captions. Comparators read at the passages ...".
    Evidence: the writer lessons ban process notes in JSON values.
    Fix: remove the field or shorten it to the comparator locations only.

## Checked and correct

- Lee et al. 2021: 8 subjects; four words; 48.41% DAL versus 40.99% without overt; EEGNet 34.13 to 33.65; CSP-LDA 32.59 to 28.52; five-fold CV repeated four times. All match the arXiv v1 Table 1 and Sec. 3.
- Bras et al. 2024: 24.8% speaker-independent baseline, chance 20%, Interspeech 2024 pp. 407-411. DOI matches.
- Duraisamy et al.: 79.82% covert BiLSTM average, 15 participants, five commands, fine-tuning on 15-30% of covert data.
- Target: 30.40/31.68 (n.s.), 74.16/68.99, 4 of 10 pairs (abstract "3%–5.17%"), 15 against 10 participants above 70%, 95% against 88.75%, 67.58/70.80, "all participants" (Sec. 2.6) against "all other participants" (Table 1). All verified.
- Timing labels: Lee 2021 and Bras 2024 are prior; Duraisamy (2025-02) is [concurrent] within six months of 2025-06.
- Format: English; body about 6,960 characters (within limit); no banned words before the Appendix; `short` has no slot codes; state-of-the-art cells are "–".

10 findings: 2 major, 8 minor.

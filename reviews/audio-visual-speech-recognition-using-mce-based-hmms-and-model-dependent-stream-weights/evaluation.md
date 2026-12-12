Evaluator: a language model separate from the writer

# Evaluation: Miyajima, Tokuda, Kitamura, ICSLP 2000 (isca-miyajima00_icslp)

Files checked: the review .md, verdict.json, slots.json, .json (extra), both audits, notes.json, refs, bib. Target text: papers/isca-miyajima00_icslp/source/text.txt (ISCA PDF, doi:10.21437/ICSLP.2000-446). Comparators read: isca-potamianos97_avsp (sc_text.txt), isca-jourlin97_avsp (sc_text.txt), w1502046690-nitech (Vanegas 2000), isca-vanegas98_icslp, isca-dupont98_icslp, isca-lucey02_icslp, doi-10.21437-icslp.2000-468, pmc-9370936-reliability-avsr, isca-thangthai17_interspeech. All DOIs were checked against Crossref.

Gate rerun: check_review.py reports 0 FAIL and 1 WARN ("10 papers read in full besides the target (budget 8)"). The body is 6,725 characters.

Verified correct:
- 47-81% (Abstract; Sec. 4.6; Fig. 5(c): 47/66/70/81/80/71/67% at 6-24 dB, so 67% at 24 dB).
- Visual-only 18.2% and 29.3% -> 21.4% (Sec. 4.4; Fig. 2(c), ML LT-IMS 21.4, MCE LT-IMS 18.2).
- Audio-only 11-50% (Sec. 4.3).
- 1750 tests (Sec. 4.1).
- Tenfold MD-SW step size, 0.03 vs 0.3 (Sec. 4.2).
- The "slightly better performance" quote (Sec. 4.5).
- SNR assumed known (Secs. 3.2, 4.5).
- The future-work quote (Sec. 5).
- Dupont 1998: 37 speakers, 3/1/1 pronunciations, multi-speaker and speaker-dependent.
- Lucey 2002: shots 1-3 for training and shot 4 for testing.
- Jourlin quotes and "not significant" (Abstract; Sec. 4).
- Thangthai 43.61 -> 51.29.
- Yu 2022: 51%.

## Findings

1. **major. The paper does plot the split between the two changes, but the review says it does not.**
   - Text at fault:
     - `short`: "the gain is never split between them".
     - Verdict: "The text gives only the combined gain, not each change's share (Sec. 4.6)".
     - Claims section: "only their joint gain is quantified (Fig. 5(c))".
     - Next steps: "a two-by-two comparison (ML or GPD HMMs, tied or per-word weights)".
     - Questions: "What are the error counts per SNR for each of the four HMM and weight combinations?"
   - Evidence:
     - Fig. 5(a) plots ML-HMM with GT-SW (a-1) and MD-SW (a-2).
     - Fig. 5(b) plots MCE-HMM with GT-SW (b-1) and MD-SW (b-2).
     - So all four cells of the 2x2 are reported as curves over 6-24 dB. Sec. 4.6 describes both steps: "gives better performance than that based on ML-based HMMs" and "further improved by introducing model-dependent stream weights".
     - What is missing is printed values and any spread, not the split.
   - Fix:
     - Reword `short` and the Verdict, for example: "all four HMM and weight combinations are plotted (Fig. 5(a), (b)), but only the joint gain is given in numbers, with no test".
     - Change the next-step item from "a two-by-two comparison" to "the 2x2 values per SNR with a paired test over the 35 folds".
     - Keep the question, but ask for the plotted values.

2. **major. The standing sentence says there is no shared measure, yet the review cites a near-matched concurrent number and never compares with it.**
   - Text at fault (Verdict sentence 1 and verdict.json standing): "No earlier result shares the headline's condition ... while the group's [concurrent] visual-only paper reports 74.5% accuracy on 37 speakers and four sessions". verdict.json has `prior_best: null`.
   - Evidence:
     - Vanegas et al. 2000 (w1502046690-nitech, Sec. 4.1-4.2) uses speaker-independent isolated M2VTS digits with leave-one-speaker-out over 37 speakers and the first four shots.
     - It uses the same 80x40 lip crop, 5x5 block subsampling and 128-dimensional features as the target (Sec. 4.1). Its best result is 74.5% accuracy, which is 25.5% error<!--calc-->.
     - The target's visual-only error is 21.4% with ML HMMs and 18.2% with MCE HMMs (Fig. 2(c)), on 35 speakers and five shots.
     - The review places the 74.5% next to the headline but never states the comparison. Rule 6 asks for standing with numbers.
   - Fix:
     - Give the visual-only standing: 18.2% error against the concurrent same-group 25.5% under near-matched conditions (35 vs 37 speakers, five vs four shots, both leaving one speaker out). Label it [concurrent].
     - State that the audio-visual headline is relative to the authors' own baseline and has no external match.
     - Fill `standing.prior_best` with the Vanegas figure and its conditions, or explain why it is not admitted.

3. **major. The group's 1998 lip-reader is counted as one of the 7 non-discriminative HMM recognizers, but neither audit counts it.**
   - Text at fault (M03 GPD section, Usual approach): "Of 24 earlier audio-visual recognizers, 8 describe HMM classifiers, and 7 of those 8 name no discriminative criterion, the group's own 1998 lip-reader among them [5]".
   - Evidence:
     - The 7 pids in the M03-avsr-discriminative-hmm-training audit are isca-andreobrecht97_avsp, isca-cox97_avsp, isca-dupont98_icslp, isca-jourlin97_avsp, isca-matthews96_icslp, isca-matthews98_avsp and isca-rogozan97_avsp.
     - isca-vanegas98_icslp is not among them.
     - Vanegas 1998 is visual-only (Tulips1), and the stated inclusion rule excludes single-modality studies.
     - The citation also makes the read-budget WARN worse. Here [5] works as a same-group-prior marker rather than as a member of the count.
   - Fix: drop "the group's own 1998 lip-reader among them [5]" from that sentence. If the same-group point is wanted, say separately that the group's earlier visual-only HMM lip-reader (Tulips1) used Baum-Welch (maximum likelihood) training (Vanegas 1998, Sec. 2), and label it outside the 24-study count.

4. **minor. The Potamianos 1997 precedent is described as broader than it is.**
   - Text at fault:
     - Verdict: "GPD-trained word HMMs had already beaten Viterbi-trained ones [3]".
     - Body: "the one earlier HMM system with a discriminative criterion".
   - Evidence:
     - In Potamianos et al. 1997, Table 3 gives a GPD row only for the two visual-only recognizers: 62.3 -> 67.7 (geometric) and 83.5 -> 93.2 (DWT) word accuracy.
     - No audio-only GPD result is given.
     - The audio-visual models in Fig. 5 "are Viterbi trained on matching noisy conditions".
     - Sec. 5 says only that "All HMM models can be further improved" by GPD.
     - The task is single-speaker connected digits.
     - It is a true prior (AVSP, Sept. 1997), and the target does not cite it.
   - Fix: write "GPD-trained visual-only word HMMs had already beaten Viterbi-trained ones in a single-speaker study [3]; the audio-visual models there remained Viterbi-trained". Optionally add that MCE/GPD HMM training for audio recognition goes back to Chou et al. 1992, which the target cites as ref. 4. On the audio side that precedent is what makes the change standard. The `standard` verdict stands.

5. **minor. The "at most about 12 errors" arithmetic is loose, and the Verdict stretches it to "high SNR" in general.**
   - Text at fault:
     - Claims section: "the 67% reduction there is a difference of at most about 12 errors in 1750 tests".
     - Verdict: "At high SNR the reductions rest on at most a dozen errors out of 1750 tests".
   - Evidence:
     - At 24 dB the ML audio-only error is 0.69% (Fig. 2(b)), which is about 12 errors in 1750<!--calc-->. The baseline audio-visual error is at or below this (Sec. 4.6), so the baseline has at most about 12 errors.
     - A 67% reduction is therefore a difference of at most about 8 errors (12 -> 4)<!--calc-->.
     - At 21 dB the bound is already 1.54%, about 27 errors, and at 18 dB it is 3.20%, about 56 errors<!--calc-->. Only 24 dB fits "a dozen".
   - Fix:
     - Claims section: "at 24 dB the baseline makes at most about 12 errors in 1750 tests, so the 67% reduction is a difference of at most about 8 errors<!--calc-->".
     - Verdict: "At 24 dB the reduction rests on at most about 8 errors out of 1750 tests<!--calc-->".

6. **minor. The deciding cited prior for weight training is left undetermined.**
   - Text at fault (Appendix): "2 are undetermined (Movellan 1998; Potamianos and Graf 1998)". The body says "The target credits GPD weight training to Potamianos and Graf (Sec. 1) [8]".
   - Evidence:
     - [8] is the target's only cited audio-visual prior, and it decides whether GPD-trained per-class weights already existed.
     - The available abstract (IEEE; ICASSP 1998, 6, 3733-3736) describes GPD estimation of stream exponents for a two-stream HMM on single-speaker connected letters. It says nothing of class-dependent exponents.
     - The review does not show this paper being read, and it has no source in the collection.
   - Fix: obtain and read [8], at least at the passage on how the exponents are tied, and classify it. If it uses global exponents, state that GPD weight training [8] and per-unit weights [4] were separate priors that the target combines. That is the precise basis for `standard`.

7. **minor. Nakamura et al. is mischaracterized as assuming a known SNR.**
   - Text at fault: "tune one shared pair per noise condition on 15 adaptation words, also assuming a known SNR [9]".
   - Evidence: Nakamura et al. (ICSLP 2000-468) adapt the weights on 15 words recorded in the test environment (Sec. 3 and the experiments section). That assumes adaptation data from the test condition, not a measured SNR. Its criterion is described as "a kind of approximation of the minimum classification error". That makes it a concurrent discriminative weight estimator, which is relevant here and not mentioned.
   - Fix: "...on 15 adaptation words recorded in the test condition, with a criterion the authors relate to minimum classification error [9]".

8. **minor. The concurrent same-group version of this work is not mentioned.**
   - Text at fault: the M03 sections and Appendix, which do not mention it.
   - Evidence: the target attributes the framework to its own ref. 5, Miyajima, Tokuda, Kitamura, "Audio-visual speech recognition using minimum classification error training," NNSP 2000, Dec. 2000 ("using GPD-trained model-dependent stream weights [5]", Sec. 1). This is a [concurrent] same-group report of the same design. The writer lessons require the authors' own papers to be checked and labelled.
   - Fix: add one Appendix line naming it as [concurrent], same group, same framework, and say whether it was merged as a version or counted. No body change is needed unless it reports the 2x2 numbers missing here, so check that.

9. **minor. "GPD buys no accuracy" generalizes beyond what the paper shows.**
   - Text at fault: "its own tied-weight result shows GPD buys no accuracy: exhaustive search 'gives slightly better performance' (Sec. 4.5)".
   - Evidence: Sec. 4.5 compares the two only under global tying, where exhaustive search is possible. With per-word weights (20 weights) an exhaustive grid is impractical, and that is why the gradient method is used. The sentence is an inference.
   - Fix: "under global tying, where a grid search is possible, GPD gives no gain over it (Sec. 4.5); its use is to make per-word weights tractable".

10. **minor. Process wording remains in the Appendix.**
    - Text at fault: "every candidate has an include or exclude decision" and "Every keyword match first public before 2000-04 was inspected (2: ...)".
    - Evidence: both are process statements. The format asks for plain data.
    - Fix: "Keyword matches first public before 2000-04: 2 ([3], included; a human speechreading-training study, excluded)". Drop the "every candidate" clause.

11. **minor. The page range of reference 9 is wrong.**
    - Text at fault: "*6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 3, 20–23".
    - Evidence: Crossref for 10.21437/ICSLP.2000-468 gives vol. 3, pp. 20-24.
    - Fix: change it to 20–24 in the .md, .bib and refs.json.

12. **minor. The new topic table is justified, but its denominator mixes two questions.**
    - Assessment: no published table covers discriminative HMM training (components/M03 has avsr-stream-weight-setting but nothing on MCE, MMI or sequence training). The title names MCE-based HMMs as a changed component, so the new topic M03/avsr-discriminative-hmm-training is warranted.
    - Text at fault (table cell for M03): "Weights shared by all classes (11 of 14 stating a rule); of 8 earlier HMM systems, those with no discriminative criterion (7)", with slots `n: 8, matched: 7`.
    - Evidence:
      - The slot count stands for only one of the two topics. The cell wording is hard to parse.
      - The population is limited to audio-visual recognizers. Visual-only HMM lip-readers (e.g. Vanegas 1998, ML/Baum-Welch) and the audio ASR practice of the time (MCE since 1992, the target's ref. 4) are both outside it, so "usual approach" for HMM training rests on 8 systems.
    - Fix: rewrite the cell as "One weight pair for all classes (11 of 14); HMMs with no discriminative criterion (7 of 8)". In the Appendix, state that the boundary excludes visual-only lip-readers.

13. **minor. The read-budget WARN is partly due to weakly used citations.**
    - Evidence:
      - Of the 10 papers read, Vanegas 1998 [5] is used once in the count (finding 3, where it is wrong) and once as an "echo" in the claims section.
      - Thangthai 2017 [6] is a state-of-the-art example that the review itself calls a "different task", so it serves the required State of the art line only.
      - The others (Potamianos 1997, Jourlin, Nakamura, Dupont, Lucey, Vanegas 2000, Yu 2022) each carry an argument.
      - Nothing besides [5] looks cited only to satisfy a gate. Thangthai is acceptable as a design example under the format.
    - Fix: after the fix for finding 3, keep [5] only for the front-end overlap point.

Count: 13 findings (3 major, 10 minor).

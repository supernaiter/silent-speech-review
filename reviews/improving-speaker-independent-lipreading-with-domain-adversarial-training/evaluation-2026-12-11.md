Evaluator: a language model separate from the writer

# Evaluation of the revised review: Improving Speaker-Independent Lipreading with Domain-Adversarial Training (Wand and Schmidhuber, Interspeech 2017)

Version check: the wiki source `papers/isca-wand17_interspeech/source/text.txt` is the Interspeech 2017 article itself (pp. 3662-3666, doi 10.21437/Interspeech.2017-421). First public: arXiv 1708.01565v1, 2017-08-04. I checked every number in the body against it.

## Findings

1. **Major. The standing and the M03 absence claim miss a prior speaker-adapted, speaker-independent lipreader.**
   Text at fault: Verdict "At publication this was the first lipreader adapted to a new speaker from untranscribed video beyond normalisation statistics (none of 161 earlier lip-reading decoders does so, Appendix)". The same claim appears in `short` ("First lipreader adapted from untranscribed target video"), in `standing.at_publication` = "first of its kind", in `standing.basis` ("None of 161 earlier lip-reading decoders adapts from unlabelled target data"), and in the Appendix ("adaptation from unlabelled target data 0").
   Evidence: Almajai, Cox, Harvey, Lan, "Improved speaker independent lip reading using speaker adaptive training and deep neural networks", ICASSP 2016 (doi 10.1109/ICASSP.2016.7472172; accepted manuscript at ueaeprints.uea.ac.uk/id/eprint/63479). It is visual-only and speaker-independent: 12 speakers reading RM sentences, with leave-one-speaker-out testing. It applies Kaldi SAT with a per-speaker fMLLR transform, and Sec. 3 says "The fMLLR is also applied to the features of the test speaker." Sec. 4 says "The largest performance increase appears to come from the addition of SAT." In a held-out-speaker test, that transform has to be estimated without the test speaker's transcripts. This is my inference from the protocol, and it matches the standard Kaldi decode-with-fMLLR recipe. So this is adaptation from untranscribed target video beyond normalisation statistics, 17 months before the target.
   Two more points support this. First, the survey in the wiki (Burton et al., arXiv 1810.10597) says: "The two most significant works in speaker-independent lipreading are by Wand et al. [25] and Almajai et al. [26]." Second, the topic table this review reuses already lists "SAT with MLLT for lip reading (Almajai et al. 2016)" as known and missing from the population (M03-visual-speech-speaker-adaptation audit, user-dependent-padding inclusion note). There is also a [concurrent] case: Thangthai and Harvey, Interspeech 2017 (wiki `isca-thangthai17-dnnsdt`), report speaker-independent TCD-TIMIT lipreading with SAT/fMLLR, rising from 19.56% to 24.57% word accuracy (GMM).
   Fix:
   - Drop "first lipreader adapted ... from untranscribed video" everywhere.
   - Set `at_publication` to "no shared measure" (Almajai uses RM continuous speech, so it is not like-for-like with GRID isolated words) and name Almajai 2016 as the prior speaker-adapted lipreader.
   - Change the Appendix count "adaptation from unlabelled target data 0" to at least 1, and add Almajai 2016 to the population and to the M03 Usual approach.
   - Keep the narrower claim, which still holds: the first gradient-reversal (adversarial) speaker removal in visual speech.
   - Add Thangthai 2017 as [concurrent].

2. **Major. The M03 "ahead" rationale rests on the wrong deciding priors, and the missing-baseline criticism should name the matched rival.**
   Text at fault: "the closest earlier designs are the group's unsupervised MLLR for EMG sessions [4] and acoustic recognizers trained against labelled noise conditions [5], [6]".
   Evidence: Almajai 2016 (finding 1) is a closer prior. It uses the same signal and the same aim (speaker-independent lipreading), with an unsupervised test-speaker transform. The target does not cite it (target refs [1]-[41]). Under rule (a), "ahead by design" survives only if the design is defined as an adversarial or identity-confusion objective. It does not survive as "adaptation from untranscribed target video".
   Fix:
   - Make Almajai 2016 a deciding prior, read it, and cite it.
   - Restate the M03 design as "reversed-gradient speaker removal" in both the Verdict and the M03 section.
   - In the last Verdict sentence, change "no MLLR-style or fine-tuning baseline is run" to name fMLLR/SAT [Almajai 2016] as the established visual-speech adaptation the paper neither runs nor cites. This makes an existing point sharper; it is not a new demand.

3. **Minor. The identity-classifier count contradicts itself.**
   Text at fault: "Across all signals, 16 studies besides the target train an encoder against an identity classifier (Appendix): the 3 earlier ones use no adversary; 8 of the 12 [later] ones name gradient reversal".
   Evidence: the Appendix lists 17 keyword-match studies: the target, 3 prior with no identity adversary, 12 [later], and 1 excluded talking-face study. That makes 16 non-target studies, of which only 12 (all [later]) train against an identity classifier. The 3 prior studies do not, and the excluded study is not in the population.
   Fix: "Of 15 studies in the population besides the target, the 3 earlier ones use no identity adversary; all 12 that do are [later], and 8 of them name gradient reversal (Appendix)."

4. **Minor. The repetition wording overstates what is reported.**
   Text at fault: "its gain repeats over ten evaluation speakers: ahead".
   Evidence: Table 4 gives only means and paired one-tailed p-values over speakers 10-19. Per-speaker evaluation values are not reported, and the review itself says so in M12 ("no per-speaker values (Table 4)"). The per-pair breakdown exists only for the development speakers: Fig. 3, "In eight out of nine cases ..." (Sec. 5.3).
   Fix: "its gain is significant in a paired test over ten evaluation speakers (p = 0.0030, Table 4) and appears in eight of nine development pairs (Fig. 3, Sec. 5.3)."

5. **Minor. The "today" anchor is not the best value the review itself cites, and it is compared across metrics.**
   Text at fault: Verdict "today unlabelled adaptation on unseen GRID speakers takes sentence WER from 9.59% to 6.99% [2], so the numbers are superseded". Also `standing.today` = 6.99%.
   Evidence: in the M03 section, the review cites SIFLip at 6.23 on the same unseen-speaker GRID split with no target data (arXiv 2506.07572, Table 1), which is lower than 6.99. The 9.59 → 6.99 numbers are verified in bmvc23-separable-vsr, Table 5 and Sec. 4. "Superseded" also compares sentence WER on the LipNet split (29 training speakers) with 51-way isolated-word accuracy from 1 to 8 source speakers. Different metric, task and number of source speakers.
   Fix: give the best value today (SIFLip 6.23, with its CER/WER label caveat) or say explicitly that the best adaptation-based value is 6.99. Replace "so the numbers are superseded" with a statement that there is no shared measure and that later systems work under a different task, metric and training-speaker count.

6. **Minor. The state-of-the-art table cells are not for the same task and condition.**
   Text at fault: M03 cell "[2] (2023): unseen GRID speakers, unlabelled adaptation, 6.99% sentence WER". M12 cell "[2] (2023): 4 held-out GRID speakers, per-speaker WER".
   Evidence: the target is 51-way isolated-word classification measured by accuracy. LSHUC is sentence recognition measured by WER, with a different split and number of speakers. The review's own text says "units and speaker counts differ, so the large gap is not one number." Format rule 4 requires "–" when the task or condition differs.
   Fix: set both cells to "–", or reword them to a like-for-like condition if one exists. None is in the review.

7. **Minor. The Bonferroni argument is the reviewer's own and should be labelled as one possible correction.**
   Text at fault: "at 0.05/6 the four- and eight-speaker results (p = 0.0261 and 0.0266) no longer pass<!--calc-->".
   Evidence: the arithmetic is right (0.05/6 ≈ 0.0083). The p-values match Table 4. The authors pre-state the six hypotheses together (Sec. 5.4), so a family-wise correction is defensible. Holm would give the same outcome.
   Fix: none required beyond keeping the `<!--calc-->` marker. Optionally add "(Bonferroni or Holm)".

8. **Minor. A JSON value contains a process note.**
   Text at fault: extra.json `verification_status.open_items[0]` "The Bonferroni reading of the six one-tailed tests and the absolute changes are the reviewer's calculations".
   Evidence: this is a note about the review's own process, not a gap in the paper.
   Fix: delete it. The `<!--calc-->` markers already carry this.

## Checks that passed

- **Numbers.** 18.7/24.1, 40.0% (Table 3), 28.9% (Table 4), 5.3%/1.1% with p = 0.1367/0.3555, 49.3%, 13.5→19.2 and 5,490 target sequences all match the source. So do the z-normalisation per speaker over its training set (Sec. 3), the branch at the second feedforward layer (Sec. 4), the absence of a speaker probe, and the quotes "around 40%" and "smaller but still substantial" (Abstract). The M12 arithmetic is correct.
- **Citations.** The DOIs (10.21437/Interspeech.2017-421, 2016-879, 2018-2318, 2019-3237, 2015-522, 2014-301; 10.1109/ICASSP.2016.7472852; 10.1016/j.neucom.2016.11.063; 10.23919/EUSIPCO54536.2021.9616266; 10.1109/TASLP.2021.3091805; 10.5220/0003169702950300; 10.1162/neco.1992.4.6.863) and the arXiv ids (1708.01565, 2310.05058, 2506.07572, 1612.01928, 1409.7495, 2105.09652, 1601.08188, 2201.05845) all resolve to the stated titles and authors.
- **Labels.** Sun et al. (Neurocomputing) was first deposited on 2017-02-07, inside ±6 months of 2017-08-04, so [concurrent] is correct, though only just. The [later] labels are correct.
- **Format.** English only. Body is about 6,830 characters, from Verdict to the Appendix. No pipeline words appear before the Appendix. `short` has no slot codes. The M12 section names the conclusion it undoes ("significant in all cases in which the entire target speaker data is used", Sec. 5.4).

Count: 8 findings (2 major, 6 minor).

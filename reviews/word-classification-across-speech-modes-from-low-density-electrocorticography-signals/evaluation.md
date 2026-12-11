Evaluator: a language model separate from the writer

# Evaluation: Word classification across speech modes from low-density electrocorticography signals (doi-10.1088-1741-2552-ae3a1b)

Source checked: the Version of Record in the wiki source folder (sc_text.txt, J. Neural Eng. 23 016016, received 15 Sep 2025, published 2 Feb 2026). It is the target article. Comparators checked at the passages cited: Martin 2016 (pmc-4863149-wordpair), Kunz 2024 preprint (doi-10.1101-2024.10.04.616375), Komeiji 2024 (doi-10.1038-s41598-024-62230-9), Wandelt 2024 (doi-10.1038-s41562-024-01867-y), Soroush 2022 preprint (doi-10.1101-2022.08.04.502829), Proix 2022 (doi-10.1038-s41467-021-27725-3). DOIs for refs 1, 3, 4, 6 and 9 and their published versions were checked against Crossref; all titles, venues, volumes and pages match.

Checks the caller asked for:
- Standing. Martin 2016 states "pairwise classification accuracy reached 88.3% for one classification pair" (imagined), group mean 58%, and listening and overt means "89% and 86%". The target's best pairs are 84.94% (performed, P25), 83.22% (perceived, P21), 70.58% (imagined, P25) (§3.1). Imagined is best pair against best pair. Overt and listening are the target's best pairs against Martin's means. That mix is fine for the conclusion: a maximum below the prior mean implies a maximum below the prior maximum. But the stated basis is wrong (finding 3). Martin is a reasonable best prior for binary imagined-word classification from clinical ECoG. I found no stronger matched earlier result. Proix 2022 reports binary imagined classification only at ">60%". Kunz is not a fair "today" anchor (finding 2).
- M03 precedents. Komeiji 2024: confirmed. In 16 patients with ECoG, a Transformer trained on overt speech decoded covert speech at 46.3% token error rate (TER), against 46.6% when trained on covert speech. Wandelt 2024: confirmed with qualifications. Its Methods train a classifier on one task phase and test it on every other phase. In participant 1 a model trained on internal speech was "significantly lower when tested on data recorded in the auditory cue phase". The analysis covers one participant with intracortical recordings from the supramarginal gyrus. It tests shared representation and was not used to improve an imagined decoder.
- Confound and z-scoring. Confirmed against §2.2-§2.4. Listening occurs only as the instruction phase. The listening epoch is 0-1 s after word onset. The execution epoch starts 1.5 + 0.5 + 0.5 = 2.5 s after onset. Transfer z-scores "for each dataset separately". Within-mode models z-score "using the mean and standard deviation computed on the training set". Augmentation draws other-mode trials "randomly". The z-scoring point is overstated (finding 5).

## Findings

1. **major. Soroush et al. misrepresented as contradicting cross-mode transfer.**
   - Text at fault (M03 section): "Its result agrees with Komeiji et al. and Kunz et al. but contradicts Soroush et al., whose overt-trained models were not above chance on mouthed or imagined data [6]".
   - Evidence: the quoted sentence in Soroush (preprint, Discussion) describes only the "overt" channel group. That group is defined as channels that failed cross-mode transfer, so the failure holds by construction. The same paper's multi-channel results say the opposite: "All multi-channel WM and CM models performed significantly better than chance-level (p < 0.05 ...), except for the overt-to-mouthed and overt-to-imagined models of Participant 3" (section B, Fig. 10). Soroush also built speech-activity detectors, not word classifiers. The target cites it for that reason (§1, "Models to detect speech events").
   - Fix: replace with "Soroush et al.'s overt-trained speech-activity detectors also transferred above chance to imagined speech in all but one participant [6]". Keep Proix as the only dissenting expectation. Update the reference note for [6].

2. **major. The "today" standing anchor is not like-for-like.**
   - Text at fault (Verdict sentence 1, and verdict.json `standing.today`): "the strongest imagined-speech decoding today, from intracortical arrays with attempted-speech training data, reaches 14% to 33% word error online on 50 words [3]".
   - Evidence: Kunz et al. differ from the target on every condition that decides the result:
     - microelectrode arrays in motor cortex;
     - three participants with dysarthria (two with ALS, one after pontine stroke);
     - sentence decoding through a phoneme RNN and "a language model decoder";
     - word error rate, not closed-set accuracy;
     - first public October 2024, so it was already prior at the target's publication and says nothing about a change since.
   - The standing rule needs the same task, data, metric and scorer. Of the read works, the closest closed-set imagined-word result is Wandelt 2024: 79% online on eight words in one participant and 23% in the second, intracortical. It is still a different sensor.
   - Fix: state today's standing on the matched task, e.g. "no later binary or five-word imagined classification from clinical ECoG exceeds Martin et al. (2016)". This holds only if the population confirms it; name a later matched result if one exists. Then give Kunz, and optionally Wandelt, as context with all deciding conditions named (sensor, participants with dysarthria, language model, WER vs accuracy). Set `standing.today` to the matched statement.

3. **minor. The standing basis misstates what is compared and omits the means.**
   - Text at fault (verdict.json `standing.basis`): "Both sides are best-pair maxima from clinical ECoG; the target's five-word task has no earlier counterpart".
   - Evidence: for overt and listening, the prior side is Martin's means (89%, 86%), not maxima. "No earlier counterpart" is an absence claim with no search behind it. Five-class word classification from intracranial recordings is not obviously unprecedented. The two studies also differ in vocabulary (six English words, 15 pairs, against five Dutch words, 10 pairs), features (high gamma with SVM-DTW, against seven-band envelopes with LDA) and the number of pair × participant cells the maxima are taken over.
   - Fix: "Imagined: best pair against best pair (70.58% vs 88.3%; Martin's imagined mean 58%). Overt and listening: the target's best pairs fall below Martin's means." Drop "no earlier counterpart" or bound it to the topic population.

4. **minor. The basis for "attenuated performed speech" is misattributed.**
   - Text at fault (Verdict last sentence): "The reading of imagined speech as attenuated performed speech rests on an untested 2.48-point difference in mean transfer accuracy (§3.3)".
   - Evidence: §4 rests the "attenuated version" sentence on transfer and augmentation working at all, in four participants above chance only with other-mode data, and on Kunz et al. The 26.98% vs 24.50% difference underpins a different sentence: "Transfer from performed speech was more successful than from perceived speech, suggesting a stronger similarity between imagined and performed speech" (§4). The arithmetic 26.98 - 24.50 = 2.48 is correct. These means cover only models above chance (§3.3).
   - Fix: "The claim that imagined speech is closer to performed than to perceived speech rests on an untested 2.48-point difference between means of above-chance models only (§3.3, §4)<!--calc-->."

5. **minor. The z-scoring point is presented as a confound on a par with cue carry-over.**
   - Text at fault (Verdict): "so the listening-to-imagined gain is not separated from cue carry-over or test-set normalisation". Also the bullet "Within-mode models use training-fold z-scores, transfer models those of the whole target set (§2.4)".
   - Evidence: the description in §2.4 is correct. But the normalisation uses no labels and cannot put word identity into the test features. It is a label-free adaptation to the target set that the within-mode baseline lacks. That mismatch can favour transfer, but it is not leakage. Augmentation also z-scores "separately for each dataset", and §2.4 does not say whether the imagined part uses training-fold statistics.
   - Fix: word it as an unmatched comparison: "transfer adapts to the whole imagined set's statistics without labels, which the within-mode baseline does not, so the comparison is not matched for normalisation". Keep cue carry-over as the main confound.

6. **minor. Wrong account of how the target cites Wandelt.**
   - Text at fault: "the target cites that study only for its trial design (§2.2)".
   - Evidence: §1 also lists Wandelt et al. 2024 among "A limited number of studies attempted to decode imagined speech".
   - Fix: "the target cites that study as an imagined-speech decoder and for its trial design (§1, §2.2), but not for its cross-phase test". Add that the cross-phase test covered one participant with intracortical recordings. Adjust the reference note "cited by the target for its paradigm".

7. **minor. Participant denominator.**
   - Text at fault (Verdict): "New is a per-participant comparison of transfer and augmentation from three modes in ten participants".
   - Evidence: transfer into imagined speech is shown for "each participant who performed imagined speech blocks" (Fig. 7 caption), and the Abstract reports gains in seven. The ten-participant count applies to the whole cohort, not to the imagined comparison.
   - Fix: "in the participants who performed imagined blocks (of ten implanted)". Give the number from supplementary table 2 if it is available.

8. **minor. The "overall top" bullet does not show an overreach.**
   - Text at fault: "The 'overall top' rises to 34.32% from 29.13% for P25 (§3.3), but the best imagined result without transfer is 30.88% for P21 (§3.1)."
   - Evidence: 34.32% still exceeds 30.88%, so "overall top performance" is literally true.
   - Fix: state the real point: "the gain over the best imagined result without transfer is 3.44 points (30.88% for P21), not the 5.19 points of the within-participant comparison"<!--calc-->. Otherwise drop the bullet.

9. **minor. A testing issue the review missed.**
   - Evidence: §2.5 tests genuine against shuffled-label models with a Wilcoxon signed-rank test over the 50 cross-validation repetitions. Repetitions that resample the same trials are not independent, so p-values are anti-conservative. For transfer, "the model was trained on the full source dataset and tested on the full target dataset" (§2.4). That gives one train/test split, and the paper does not say where the variance for the Fig. 7 transfer-vs-baseline test comes from.
   - Fix: add to "Where the claims outrun the evidence": "Significance is tested across repeated cross-validation runs of the same trials (§2.5), and the transfer condition has one train/test split (§2.4). The per-participant 'significant improvement' therefore lacks a stated unit of replication." Add the matching question for the authors.

10. **minor. The M03 state-of-the-art cell and line omit deciding conditions.**
    - Text at fault (table M03): "[3]: 14-33% WER online, 50 words, intracortical". Also the M03 **State of the art:** line.
    - Evidence: the conditions that decide Kunz's number are missing: a language model, participants with dysarthria, and historical attempted-speech data from many sessions. Komeiji (clinical ECoG, 16 participants) is the result on the same sensor class.
    - Fix: add "language model, three participants with dysarthria" to the cell and the line. Alternatively put Komeiji's 46.3% vs 46.6% TER in the cell as the clinical-ECoG result and keep Kunz in the prose.

11. **minor. Wrong figure location in the JSON.**
    - Text at fault (`<slug>.json` verification_status[1]): "means per mode are shown in Fig. 3(c) only".
    - Evidence: Fig. 3(c) shows performed speech only. Other modes are in supplementary figure 2 (§3.1).
    - Fix: "means are shown for performed speech in Fig. 3(c) and for the other modes in supplementary figure 2".

12. **minor. Audit notes under this target's key misattribute citations.**
    - Text at fault (audit `at_target_time_<slug>.design_counts`): for 10.1109/OJSP.2025.3528368, "cited by the target as its baseline WMCnet"; for 10.1109/SMC53654.2022.9945447, "cited by the target and by earlier reviews".
    - Evidence: neither appears in the target's reference list, and the target has no WMCnet baseline. These notes were carried over from another target's entry.
    - Fix: change `via` to name the work that does cite them (an earlier review or a citing paper). Check that the Appendix phrase "three works counted by citation" still holds.

13. **minor. The cue carry-over argument could be tighter.**
    - Text at fault: "Envelopes start at 0.5 Hz and delta is among the bands carrying perceived and imagined classification (§2.3, §4)."
    - Evidence: §2.3 applies 4th-order zero-phase (acausal) Butterworth band-pass filters to the continuous signal before epoching. In the 0.5-4 Hz band that spreads activity over about a second in both directions. This strengthens the case that the 1 s listening epoch and the imagined epoch, 1.5 s apart, are not independent. The design also contains its own control: instruction modes are "equally presented in each block" (§2.2), so half of the imagined trials have a written cue.
    - Fix: add the acausal-filter point to the confound bullet, worded as an inference.

Format checks: English only. No pipeline vocabulary before the Appendix. Body measured from the first heading to the Appendix is 6,926 characters, within 2,500-7,000. `short` has no slot codes. There is no M12 section. Own arithmetic (2.5 s, 20 of 45, 2.48) is marked <!--calc-->. Numbers checked against the paper with no errors: 51.04, 30.88, 49.40, 84.94, 83.22, 70.58, 80.42, 34.32, 29.13, 26.98, 24.50, the four participants, the seven participants and the 2.5 s timing.

Count: 13 findings (2 major, 11 minor).

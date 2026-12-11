Evaluator: a language model separate from the writer

# Evaluation: efficient-sensor-configuration-for-accelerometer-based-silent-speech-interfaces (rs-10442598-accssi)

Work dir: /home/user/lw/efficient-sensor-configuration-for-accelerometer-based-silent-speech-interfaces/ (local fallback).
Gate rerun by the evaluator: check_review.py gives 0 FAIL and 1 WARN (12 papers read in full besides the target against a budget of 8), with 6,817 body characters.

Checked and correct: the version is Research Square v1, posted 2026-07-23. The Kwon 2023 figure of 95.58 ± 1.83% on 40 silent words with four accelerometers matches the target (Sec. 1); the Kwon paper itself has no source text, so this value relies on the target's account. Liu 2024 reports 97.4% on 93 words, n = 8, with a 30%/70% split drawn from randomly mixed folds (source text). Meltzner 2018 ran an exhaustive search over "11-choose-k subsets ... totaling 2047 possible subsets", and the best subset (8 sensors) reached 10.4% WER on subvocal speech (source text). All of the following arithmetic checks out: the group sizes 6/78/36 at three sensors; 48 two-region and 204 three-region sets at five sensors (204/48 = 4.25); 81% and 93% base rates at five and six sensors; 2.71 and 1.01 points; 8 of 20 from "12 of 20" (Fig. 11); and the single-site values 85.69, 81.47, 79.44 and 77.32. The Dash figures (71.45% face only, 74.87% around the ear) and the Hwang count (70 four-of-eight subsets) match their source texts. The DOIs and arXiv ids of [1]–[9] match their titles. The prior, [concurrent] and [later] labels are right: Dash 2025-08 is prior, and Hwang 2026-02 is [concurrent].

## Findings

1. **Major. A prior accelerometer channel-count study is wrongly excluded.**
   - Text at fault (Appendix, inertial topic): "[[3]](#ref-3) and Xie et al. 2025 (six face accelerometers) compare no subsets and are excluded from the count". The audit decision for arxiv-2502.17829 says "no sensor subset compared".
   - Evidence: Xie et al. (arXiv 2502.17829, first public 2025-02) test the system with fewer channels and axes. "The mean accuracy of single channel ranges from 90.22% to 93.19%, as shown in Fig.4(a). Fig.4(b) shows the accuracy using different number of channels. The mean accuracy of two or three channels can maintain above 95%, with only a 1.5% reduction compared to six channels". Axis subsets are also tested: two axes give 95.37% against 95.57% for all six. This is a prior accelerometer study that scores reduced sensor sets with trained decoders, so it meets the review's own inclusion rule. The target cites it (as Xie et al., ICASSP 2026) only among studies that "mainly sought performance improvements through signal processing, data augmentation, and deep learning methods" (Sec. 1).
   - Effect on the review:
     - The M05 population becomes 23, with 3 accelerometer members.
     - The design count changes, to 9 of 23 if counted as a decoder-scored subset study.
     - The Verdict sentence "there the same group had compared five sites" misses the stronger accelerometer precedent.
     - The overreach the review should name is the paper's description of Xie as model-only work, while claiming accelerometer placement "has not been systematically examined" (Abstract).
   - Fix:
     - Include Xie 2025 as a prior member and recount the M05 tallies (Appendix, slots.json, audit).
     - Add Xie 2025 to the Verdict, the M05 section and the "First placement study" bullet. For example: "within accelerometers, a 2025 study had already scored one to six face-sensor subsets and kept above 95% with two or three [n]; the paper cites it only as model work (Sec. 1)."
     - The wiki text is v3 (Sep 2025). Confirm that v1 already had Fig. 4; it is prior either way.

2. **Major. The M12 section overstates how far it undoes the coverage claim, and it leaves out the 3- and 4-sensor evidence and the second word set.**
   - Text at fault: "Base rates carry the consistency claim (Sec. 4): 81% of five-sensor and 93% of six-sensor subsets span all regions"; "favors coverage but rests on one triple"; "raised because it undoes the coverage claim".
   - Evidence: in both word sets, the best 3-sensor and best 4-sensor sets span all three regions.
     - Table 3: {1, 4, 5} and {1, 7, 4, 5}.
     - Table 7: {1, 8, 5} and {1, 8, 5, 10}.
     - Only 36 of 120 three-sensor subsets (30%) and 126 of 210 four-sensor subsets (60%) span all regions. Under the base rates alone, all four best sets spanning all regions has about 0.3² × 0.6² ≈ 3% probability, treating the sets as independent (rough).
     - The best-pair-does-not-extend pattern also repeats in the second word set: the best pair {7, 5} is not contained in the best triple {1, 8, 5}. So the point does not rest on one triple.
     - At three sensors, the larger two-region group (78 sets) did not beat the three-region group (36 sets): 90.95% against 90.98%. That runs against a pure "bigger group wins" explanation.
   - What still stands: the five-sensor significance test (p = 0.0009) compares maxima of unequal groups, selected and tested on the same folds, and coverage is tied to site quality. That undoes the named five-sensor conclusion, not the coverage pattern as a whole.
   - Fix:
     - Restrict the claim to the five-sensor test.
     - Replace "Base rates carry the consistency claim" with a sentence that gives the 30%/60% base rates at three and four sensors and admits that this pattern exceeds them<!--calc-->.
     - Drop "rests on one triple" or add the second-set pair and triple.
     - Change "undoes the coverage claim" to "undoes the five-sensor significance claim" (Verdict and M12 last sentence).

3. **Minor. "Mostly" misstates a plurality.**
   - Text at fault: "worn-sensor decoders that reduce their sensor set mostly score subsets with trained decoders, 8 of 22 earlier studies".
   - Evidence: 8 of 22 is 36%, and 4 of the 22 are unresolved.
   - Fix: "most often score subsets with trained decoders (8 of 22, the largest design group; Appendix)".

4. **Minor. Kwon 2023 is counted as a subset search on thin evidence, and the review describes it inconsistently.**
   - Text at fault: the Appendix lists [[2]](#ref-2) among "partial or greedy 6", and the audit says "subsets of five accelerometer sites, four-site set best". The M05 prose says "The same group had dropped a zygomatic site from five".
   - Evidence: the target says only that "five accelerometer positions were initially selected, but the highest recognition accuracy was achieved with a four-sensor configuration that excluded the zygomatic site" (Sec. 1). Kwon 2023 has no source text, so a search over subsets is not shown. This is a fixed removal.
   - Fix: move it to "fixed removals or additions". This gives 7 of 22, or 8 of 23 with finding 1. Alternatively, state in the Appendix that its design is unresolved beyond the target's account.

5. **Minor. "First placement study" is presented as an overreach that the paper does not make.**
   - Text at fault: "**First placement study.** Claimed in Secs. 1 and 4; true for accelerometers only" (also in the Verdict: "holds only for accelerometers").
   - Evidence: the claim is already restricted to accelerometers. Sec. 1 says "the first study to systematically investigate both sensor count and placement strategy in accelerometer-based SSIs", and Sec. 4 says "first to systematically examine accelerometer-specific sensor placement". The authors also report the Kwon 2023 five-site comparison themselves (Sec. 1). Presenting this as the review's own finding breaks the rule on crediting the authors' statements.
   - Fix:
     - Quote the claim in full.
     - Name the real overreach: Xie 2025 (finding 1), and Meltzner 2018 being cited only as a recognizer even though it ran the same exhaustive design.
     - Credit the five-site point to the authors (Sec. 1).

6. **Minor. The {5, 7, 8} bullet treats both values as same-data figures.**
   - Text at fault: "its 90.14% and 89.82% come from the same data (Sec. 4)".
   - Evidence: the choice rested on wearability and on rankings from the original word set (Sec. 4). The 90.14% is on the data that chose it. The 89.82% is on the second word set (five participants), which is the paper's only partly held-out figure, although the results in Table 7 were known when the set was proposed.
   - Fix: "90.14% is on the data that chose the set; 89.82% comes from the second word set, five participants, after its results were known (Sec. 4, Table 7)."

7. **Minor. The production mode of the Liu 2024 comparator is understated.**
   - Text at fault: "(random 30/70 split, sound recorded)" in the Verdict and in standing.prior_best.
   - Evidence: the source text says "The speech movements captured by our lip speech interface and the sound of the speakers were recorded at the same time for comparison." The speakers produced sound, so this is not a silent condition. Liu also uses a head IMU as a reference (the standing JSON says so; the M05 text says "Two face inertial sensors").
   - Fix: write "spoken with sound" or "voiced" plainly, so the reader sees that the production mode differs from the target's silent words.

8. **Minor. The standing sentence orders numbers across unmatched conditions and hides the selection on the headline.**
   - Text at fault: "92.30% on 100 silent words ... sits below the same group's 95.58% on 40 words ... and 97.4% on 93 words".
   - Evidence: standing.at_publication is "no shared measure". The vocabularies differ (100, 40 and 93 words, so chance levels differ), as do the splits and the production mode. "Sits below" still reads as a ranking. The 92.30% is also the maximum of 252 five-sensor subsets, chosen on the same test folds (Sec. 2.4.1).
   - Fix: lead with the absence of a matched result and give the two values as context only. Add "best of 252 five-sensor sets chosen on the test folds" to the headline, or to the M12 section.

9. **Minor. The known-item recall denominator is described inaccurately.**
   - Text at fault: "Known-item recall, three EMG subset studies in the target reference list: 2 of 3 (0.67)".
   - Evidence: the target cites four surface-EMG subset studies: Meltzner 2018, Zhu 2021, Zhu 2024 and Salomons 2025. The audit seeds are the three of these that are in the collection.
   - Fix: "three of the four EMG subset studies in the target reference list that have source text: 2 of 3 (0.67)".

10. **Minor. The M05 population misses an earlier decoder-scored subset study that the [concurrent] comparator names.**
    - Evidence: Hwang et al. 2026 [[9]](#ref-9) cite Gaddy (2022, thesis, "Voicing silent speech"), which "investigated 35 randomly chosen four-channel subsets—half of the 70 possible combinations". This is a prior EMG study that scores subsets with trained decoders and is absent from the 22.
    - Fix: add it as a member with no source text, counting it under decoder-scored subsets, or give the reason for excluding it in the Appendix.

Format and citations: no Japanese, no banned or pipeline words before the Appendix, and none in the JSON fields. The `short` field has no slot codes. The body is 6,817 characters. Every state-of-the-art cell is "–", which suits the absence of a same-task result. No citation errors were found.

Count: 10 findings (2 major, 8 minor).

Evaluator: a language model separate from the writer

# Evaluation: A user-friendly headset for radar-based silent speech recognition (isca-aminidigehsara22-radarheadset)

Version check: the source text in the collection is the Interspeech 2022 paper itself (pp. 4835-4839, DOI 10.21437/Interspeech.2022-10090). All numbers in the review were checked against it, along with Wagner et al. 2022 (Sci Rep), Ferreira et al. 2022 (Sensors), Shin and Seo 2016, Maier-Hein et al. 2005 and Lee and Yu 2025. All eight DOIs resolve to the titles given; venues and years are right. The arXiv id 2509.26409 matches Lee and Yu. There is no linkedin.txt in the work dir, which is correct because the target is not an arXiv paper. The body is 6,962 characters, has no Japanese, and has no banned or process words before the Appendix. "by reading" appears only inside the Hameed et al. title.

Spot checks that passed:
- 69 g, 1-6 GHz, 100 Hz, 40 words, 5 speakers, 8 sessions and 20 runs are all correct.
- Per-speaker gains are 10.40 / -0.61 / 21.50 / 7.44 / 2.87.
- The mean gain is 8.32. Without speaker 3 it is 5.03 (72.74 vs 67.72).
- Speaker 3 gives 51.7% of the summed gain, so "half" is right.
- The two-sided sign test for 4 of 5 is 6/32 x 2 = 0.375. The arithmetic is right (see finding 6).
- The §4 "68.1%" vs the 68.18% in Table 3 and the Abstract is a real inconsistency.

## Findings

**1. Major. Wagner et al. 2022 is prior work, not [concurrent], and this changes the tallies and the M12 credit.**
- Text at fault:
  - "the same group's [concurrent] taped three-antenna system reached 88.87%" (Verdict, standing.today)
  - "as did its [concurrent] 50-word study" (M05)
  - "The group's [concurrent] radar study recorded voiced words" (M04)
  - "[concurrent]" on ref 3
  - In the Appendix: "concurrent 2022-03 to 2023-03" and "held-out session after remounting skin antennas 0 of 7"
- Evidence:
  - The Sci Rep article was published online 9 March 2022 (PMC epub date; Crossref 2022-03-09). The target was first public on 18 September 2022 (Crossref). The gap is 6 months and 9 days, which is outside the ±6-month window.
  - The window is only borderline by month, but the target treats [17] as its prior baseline: "four were recorded using the tape-based fixation method of the antennas according to [8, 17]" (§3.2), and it compares against "[17] achieved 79.5%" (§5).
  - Wagner used leave-one-session-out after removing and reattaching all antennas with fresh tape ("all three antennas were removed after each session, the adhesive tape replaced and then reattached", Methods).
  - So among the earlier RF recognizers, one held out sessions after remounting skin antennas. The M12 count of 0 is wrong, and the target's protocol copies its own group's earlier design.
  - The M05 tally also changes: skin-contact with tape becomes 2 of 8 (Birkholz 2018, Wagner 2022).
- Fix:
  - Relabel ref 3 as prior. Recount the population (8 prior, 2 concurrent).
  - M05: "five of 8 ... contactless; the three skin-contact systems are this group's, two of them taped".
  - M12 Appendix: "held-out session after remounting skin antennas 1 of 8 (the group's own taped system [3])". In the Verdict, replace "above the radar habit of the time" with "the group's own protocol from [3], still rare in radar".
  - Drop [concurrent] in all four places.

**2. Major. The standing anchors are not like-for-like. The closest prior figure is 79.5% from the group's taped system, not 81.79% or 88.87%.**
- Text at fault:
  - "the closest prior radar result with a held-out session is 81.79% for one speaker on 13 words with a contactless radar" (Verdict; standing.prior_best)
  - "taped three-antenna system reached 88.87% on 50 words for two speakers" (Verdict; standing.today)
- Evidence:
  - The target itself says "[17] achieved 79.5% mean accuracy across two speakers with a narrower frequency band (1-2.5 GHz), an identical feature set, a larger corpus (50 German words)" (§5).
  - 88.87% is Wagner's headline figure. Wagner's Fig. 7 caption says the best inter-session results use "feature set 5 for subject 1 and feature set 6 for subject 2", that is, per-subject feature sets chosen on test accuracy. It is not the matched feature set.
  - Ferreira's 81.79% is the best classifier for the best speaker ("Speaker 1 obtained higher recognition results overall, being the best accuracy value obtained from the BAG classifier (M = 81.79)"). The other speakers reached 67.95% and 71.79%, so the three-speaker mean of best results is 73.84%<!--calc-->. That setup also trains on one session and tests on a session recorded three months later, with no sensor on the body.
  - Wagner (taped, remounted, same lab, same BiLSTM, same features) is the protocol-matched prior. Only the vocabulary (50 vs 40), the speakers (2 vs 5), the antenna count and type, and the band differ.
- Fix:
  - Keep "no shared measure", but set prior_best to "79.5%, 2 speakers, 50 words, taped skin antennas remounted between sessions, identical feature set [@wagner2022sfcw] (88.87% with per-subject feature sets)".
  - Cite Ferreira as a three-speaker mean of 73.8%, or as "81.79% for its best speaker".
  - Add a sentence noting that the headset's 76.50% and the tape baseline's 68.18% both sit below the group's earlier taped 79.5%. That fact bears on how much the tape baseline here represents the earlier method.

**3. Major. The Maier-Hein quote is truncated and misread: the comparison was mask against a tape measure, in experiments the paper does not report.**
- Text at fault:
  - "sEMG work had already compared a positioning mask with tape across sessions in 2005" (Verdict)
  - "Maier-Hein et al. found the mask gave 'slightly more reliable across-sessions results than using tape'" (M05)
- Evidence:
  - Maier-Hein et al. 2005, §2: "we have produced a gypsum mask for every speaker. Holes in the masks marked the electrode positions to be used. We found in previous experiments that using the mask for position identification gives slightly more reliable across-sessions results than using tape measure."
  - The sentence ends "tape measure" (it runs across a page break). The comparison is between two ways of finding electrode positions, not between a holder and adhesive-tape fixation. The experiment is not reported in that paper.
  - The same paper also says "Although gypsum masks were used to improve placement repeatability, the poor across-sessions results indicate ... a deviation of up to 5mm" (§4.2).
- Fix:
  - Quote the full phrase "than using tape measure" and describe it as an unreported earlier comparison of position-marking methods.
  - Rest the "standard" verdict on what the authors themselves cite (ultrasound headsets, magnet glasses, the sEMG mask, §1) and on the earlier proposal in [3] (prior, per finding 1).
  - The Maier-Hein mask can stay as an example of a positioning template. Add that it still left up to 5 mm of deviation, which supports the review's request to measure displacement.

**4. Minor. The body and the Appendix disagree on the skin-contact count.**
- Text at fault: "the two that put antennas on the skin come from this group and use adhesive tape [7]" (M05). The Appendix says "skin-contact antennas held by tape 1; skin-contact, holder not stated 1".
- Fix: make the two agree. After finding 1 the count is 3 skin-contact systems: 2 taped and 1 with the holder not stated (Amini Digehsara 2021).

**5. Minor. "Not reported" for M04 is correct, but the slot's usual approach and state-of-the-art line are weak.**
- Check of the verdict: the paper never states the speaking mode.
  - The title and §1 use "silent speech" for the class of interface.
  - Words were "uttered" (§3.2) and Fig. 5 shows words "spoken in two different recording sessions".
  - Audio and radar are recorded "simultaneously", and detectSpeech segments the words (§3.2).
  - "Not reported" is right, and the conditional inference is properly marked.
- Text at fault:
  - The table's usual approach, "Silent articulation", gives no count. The section itself says the group's protocol, which the target follows ("according to [8, 17]"), was vocalized ("our results currently apply to vocalized recordings", Wagner Discussion). Only Shin 2016 is cited as silent.
  - The state-of-the-art line "no radar study in the Appendix compares voiced and mouthed words under the same holder" is an absence claim on a slot that has no audit.
- Fix:
  - Make the usual approach "Mixed: the group's taped radar protocol voiced [3], contactless radar silent [6]".
  - Write "–" for the state of the art, or give the absence claim a population.
  - Add one clause: the target reuses the recording protocol of [3], which was vocalized.

**6. Minor. The sign test is correct, but it is the wrong tool to quote alone.**
- Text at fault: "With 4 of 5 speakers improving, a sign test gives p = 0.375<!--calc-->."
- Evidence: with n = 5, a two-sided sign test cannot fall below p = 0.0625 whatever the data. A paired t-test on the per-speaker means gives t(4) = 2.19, p = 0.094, and Wilcoxon gives p = 0.125<!--calc-->.
- Fix: say "two-sided", and add the paired t-test (or say that 5 speakers cannot reach p < 0.05 by sign test). The point that the gain is not shown to be reliable then rests on more than an underpowered test.

**7. Minor. The claim that feature selection "inflates both levels, not the gap" is unsupported.**
- Text at fault: "the choice is shared by both holders, so it inflates both levels, not the gap<!--calc-->".
- Evidence: §4 picks the feature set with "the highest mean accuracy among all tested feature sets". If the mean pools both holders, the chosen set can favour one holder. Nothing guarantees the gap is unbiased.
- Fix: "so it may inflate both levels and the gap; the paper does not report the gap under the other feature sets".

**8. Minor. A question for the authors ignores what the paper says.**
- Text at fault: "In which order were headset and tape sessions recorded, and on how many days?"
- Evidence: the Abstract says the speakers recorded "alternatively with the headset and with double-sided tape".
- Fix: "The Abstract says sessions alternated between headset and tape: was the first session always taped, and how many days separated sessions?"

**9. Minor. The state-of-the-art cells for M05 and M12 do not match the condition.**
- Text at fault: the M05 and M12 cells "Held-out sessions: 91.1%, 50 words, one participant ... [4] (2025)".
- Evidence: Lee and Yu use a contactless radar with nothing to remount. Each session holds one token per word ("50 words × 20 repetitions ... across 20 sessions"), and they train on 16 sessions. M05 is about how antennas are held on the skin, so a contactless result is not the same condition. The M12 cell also omits "contactless".
- Fix: write "–" in the M05 cell (keep the Lee and Yu result in the prose and in standing.today with these conditions). In the M12 cell, add "contactless, 16 training sessions, one token per word per session".

**10. Minor. Later work from the same group is missing from the population.**
- Text at fault: "no later study in the Appendix reports a worn radar holder with a held-out-session test".
- Evidence: arXiv 2604.19362 (ref. [22]) cites Menezes, Schütze, Schaffer, Plettemeier and Birkholz, "Exploring Antenna Placement Configurations with a Radar-based Silent Speech Interface", ICASSP 2025, doi 10.1109/ICASSP49660.2025.10890284. That study had eight subjects and reached "88.94% across multiple subjects". It also cites Menezes et al., ICASSP 2025, on continuous phoneme recognition. Both are later radar recognizers from this group, and they are the likeliest users of this headset. Neither is in the 17-study population.
- Fix: add both to the population as later work. Check whether they used the headset and held-out sessions before keeping the absence sentence, and bound the sentence to the population if they cannot be checked.

10 findings: 3 major, 7 minor.

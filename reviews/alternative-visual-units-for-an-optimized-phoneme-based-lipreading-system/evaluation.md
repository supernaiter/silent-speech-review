Evaluator: a language model separate from the writer

# Evaluation: alternative-visual-units-for-an-optimized-phoneme-based-lipreading-system

Target: arxiv-1909.07147 (Applied Sciences 9(18) 3870, received 2019-08, published 2019-09-16). Earlier reports of the same work: arxiv-1710.01142 (FAAVSP 2015, the unit-size sweep) and arxiv-1710.01169 (ICASSP 2016, the two-pass training). Gate run (check_review.py, read-only): 0 FAIL, 1 WARN (read budget), body 6,860 characters.

## Findings

1. **major — standing misses a same-group, same-corpus word-correctness result far above the headline.**
   Text at fault: Verdict sentence 1, "was level with the best matched result only because it is the same result ... no later study reports this protocol"; verdict.json `standing.prior_best`, `standing.basis` ("The matched prior is the authors' own identical result").
   Evidence: Bear and Harvey, "Phoneme-to-viseme mappings: the good, the bad, and the ugly" (Speech Communication 2017; arxiv-1805.02934, in the wiki and in the M08 audit's pid lists) runs the same 12 RMAV speakers, speaker-dependent confusion-derived visemes, HTK HMMs, 10-fold cross-validation (Sec. 3.2, "this is increased to 10-fold cross-validation for RMAV speakers"), and states in Sec. 4.3: "In Figure 7 (bottom) we have plotted the word correctness achieved for each RMAV speaker ... the correctness scores achieved range from 26.67% to 41.53%". That is 3-4x the target's 0.09-0.10. The authors' CSL 2018 paper (ref [11], arxiv-1805.02948, Table 12) instead gives RMAV word correctness of 4.74-8.04%, in line with the target. Neither the review nor notes.json/claims.md mentions arxiv-1805.02934. Either the 2017 figure is a comparable prior (the headline is then below the best, not level), or the group's own RMAV word-correctness reports disagree by a factor of 3-4 (itself an overreach/inconsistency item).
   Fix: read arxiv-1805.02934 Sec. 3.2 and 4.3 (network, training passes, scoring unit). If comparable, change `standing.at_publication` to "below the best", cite it as prior_best, and revise the Verdict's first sentence and `short`. If not comparable, name the deciding difference in one clause of the Verdict and add the 26.67-41.53% vs 4.74-8.04% discrepancy to "Where the claims outrun the evidence".

2. **major — M03 and M08 counts are report counts, not design counts.**
   Text at fault: M03 "3 of 244 earlier lip-reading decoders copy trained viseme models into phoneme models"; table cell "(3)"; M08 "5 of 244 earlier decoders sweep ... two distinct designs"; table cell "(5)"; slots.json `matched: 3` and `matched: 5`.
   Evidence: The Appendix itself says the three M03 items (arxiv-1710.01169, arxiv-1710.01288 thesis, arxiv-1710.01351 summary) are "one group, one experiment", and four of the five M08 items are "this group's 2015 sweep, reported four times". rules.txt: "dedupe multiple reports of the same experiment"; writer-brief: "A count in the table must be a design count". The 244 denominator also keeps the duplicate reports.
   Fix: M03 matched = 1 (the 2016 experiment, re-reported in the thesis and 2017 summary); M08 matched = 2 (Bear 2015; Fernandez-Lopez and Sukno 2017). Recompute the denominator after deduplicating these reports (or state that it counts reports and give both figures), and change the prose to "1 of N" / "2 of N" with the re-reports named.

3. **minor — dating choice is right but not stated; the standing label conceals that the result first appeared in 2016.**
   Text at fault: Verdict sentence 1 and `standing.at_publication: "level with the best"`.
   Evidence: The 2019 article has a new title, venue and added material (Sec. 9 network-unit study, per-speaker Figs. 10-13), and Sec. 1 calls it "an extended version of our prior work [5,31]". Under rules.txt ("only true versions of the same paper are merged"; authors' earlier designs count as same-group priors), anchoring on 2019-09 and treating 2015/2016 as priors is correct. Anchoring on 2015/2016 would reverse M03 to `ahead` (first demonstration, 0 earlier designs), so the choice decides the verdict and should be visible. "Level with the best, only because the result is a repeat" is coherent only if the 2016 value really is the best matched prior (see finding 1).
   Fix: one clause in the Verdict: the article is judged at its 2019 date as an extended journal version; the design itself was first shown in 2016 [2], where it was new. Keep `level with the best` only if finding 1 resolves in its favour.

4. **minor — the "subtracts word from phoneme correctness" claim is right, but it is an inference stated as fact, and a supporting citation is misdescribed.**
   Text at fault: Verdict "so the gain subtracts a word-correctness baseline from a phoneme-correctness score"; claims section "Phoneme-network scores are phoneme correctness (Fig. 9 caption; the 2016 unit table says the same [2])".
   Evidence: The arithmetic checks: 0.2253-0.059 = 0.166 and 0.2367-0.059 = 0.178, i.e. 0.17-0.18, and Fig. 9's caption says "The correctness unit matches the paired network unit". But the paper never states which baseline it subtracted; and its own "Effect of WLT" for the phoneme network in Table 9 is 0.02, while Sec. 10 says the 0.17-0.18 gains "are supported by ... Table 9". The 2016 unit table (Table 1) says something different: "correctness is always measured by the units of the classifier". It is the 2016 Table 2 caption ("bottom of table phoneme correctness") that supports the point.
   Fix: write "the 0.17-0.18 matches phoneme correctness 0.2253-0.2367 minus the 0.059 word-correctness baseline<!--calc-->, while Table 9's own effect for the phoneme network is 0.02", and cite the 2016 Table 2 caption, not "the 2016 unit table".

5. **minor — the Table 8 mislabel is real but understated.**
   Text at fault: "Table 8 labels all six classifier-network pairs as word correctness Cw, but its phoneme-classifier, word-network cell (0.20) is the 2016 value 0.1980, measured in phoneme units".
   Evidence: 2016 Table 1 states that correctness is in classifier units for every row, so five of the six cells are not word correctness: viseme correctness for the three viseme-classifier rows (0.0231, 0.1914, 0.0851) and phoneme correctness for both phoneme-classifier rows (0.1980). Only Word-Word (0.1874) is word correctness. The 2019 Table 8 rounds all of them and heads the column "Cw".
   Fix: "Table 8 heads all six cells Cw, but in the 2016 source only the word-classifier row is word correctness; the others are viseme or phoneme correctness [2]". This also makes the Sec. 11 conclusion point stronger.

6. **minor — Table 6 caption conflict not used.**
   Evidence: Table 6 is captioned "Phoneme correctness C for each speaker", but the sentence before it says "word correctness, Cw, of each speakers phoneme classification", and the table is "right-hand data points of Figures A1-A6", which are word correctness. Its mean is 0.06, the 0.059 baseline<!--calc-->. Given finding 4, this is the label a reader would use to dispute the review's reading.
   Fix: add a half-sentence to the first bullet of "Where the claims outrun the evidence": the baseline's own table is captioned phoneme correctness, but its text and source figures give word correctness.

7. **minor — test-fold leakage: supported, but the authors' counter-claim is not engaged and an inference carries a calc marker.**
   Text at fault: "Each fold's test sentences shape the units it is scored with<!--calc-->, biasing the size curve and the 11-35 range taken from it (Sec. 7)."
   Evidence: Supported. Sec. 4.1 step 4 runs HVite "to estimate what our test samples should be" and step 5 builds confusion matrices from those outputs; Sec. 4.2: "First we sum all ten matrices into one matrix"; Sec. 4.3 reuses "the same folds as the prior steps to prevent mixing the training and test data". So test labels and predictions from every fold feed one map that is then tested on each fold. But (a) the authors claim the opposite ("to prevent mixing"), which the review should quote and rebut; (b) this is reasoning, not arithmetic, so <!--calc--> is the wrong marker; (c) "biasing" is asserted without a size; (d) the same maps initialise the Sec. 8 phoneme models, so the leak reaches the M03 headline too, but Sec. 10's "little difference in which P2V map" suggests the effect there is small.
   Fix: "Sec. 4.3 says reusing the folds prevents mixing training and test data, but the map tested on each fold is built from the summed test-set confusions of all ten folds (Secs. 4.1-4.2), so the size curve and the 11-35 range (Sec. 7) can favour sizes fitted to the test data." Drop the calc marker.

8. **minor — re-estimation-pass confound omits the authors' own counter-statement.**
   Text at fault: "The hierarchical models get 22 re-estimation passes against 11 for the baseline<!--calc-->; with no matched-budget control ...".
   Evidence: Sec. 4.1 step 3: "more than 11 iterations and the HMM's overfit". This is the authors' implicit answer: more passes would hurt a flat-started model. No matched-budget experiment backs it, so the confound stands, but the review should credit and answer it.
   Fix: add "Sec. 4.1 asserts that more than 11 passes overfit, but shows no result for a flat-started phoneme model at 22 passes or at 11 passes from a better start".

9. **minor — the 53% comparator is attributed to the table that lists it, not to the result, and its conditions are incomplete.**
   Text at fault: "a deep-network recogniser was already listed at about 53% word accuracy under a different protocol and metric [3]"; ref [3] note "lists about 53% best word accuracy for LiLiR".
   Evidence: Thangthai and Harvey 2017 Table 1 cites "~53.00 [7]", where [7] is Almajai, Cox, Harvey and Lan, "Improved speaker independent lip reading using speaker adaptive training and deep neural networks" (ICASSP 2016), a speaker-independent result. The conditions that decide the comparison (speaker-independent, word accuracy, SAT+DNN) are not named.
   Fix: name the Almajai et al. 2016 result as the source, cited through [3], and add "speaker-independent".

10. **minor — reference [7] is mislabelled.**
    Text at fault: "Audio-visual speech recognition (JSALT 2000 summer workshop final report)".
    Evidence: the 2000 workshop was the JHU CLSP summer workshop; the JSALT name dates from 2015. Title, IDIAP RR-00-35 and the URL resolve (HTTP 200, PDF).
    Fix: "(Johns Hopkins CLSP Summer Workshop 2000 final report)".

## Checks passed

- Every DOI checked against Crossref matches its title, venue, year and pages: 10.3390/app9183870, 10.1109/ICASSP.2016.7472029 (pp. 2009-2013), 10.21437/Interspeech.2017-106, 10.5220/0006102100520063, 10.1016/j.csl.2018.05.001. arXiv ids 1710.01169, 1710.01142, 1710.01288, 1710.01351, 1704.08035, 1805.02924, 1809.06800 and 1805.02948 match their titles in the wiki copies.
- Numbers: 0.0905-0.0995, 0.2253/0.2367, 0.1980, the Table 9 misprint (0.26/0.24 for 0.2253/0.2367), 0.031-0.040, 53-68% relative, 11+11 = 22 passes, "11 to 36" in the 2016 paper, the Table 4 ten-unit map, the "novel" wording in the abstract against "extended version" in Sec. 1, the quoted "has not been shown in our results with significance", "little difference", and "more than random chance". All match their sources.
- Format: English only; no pipeline words before the Appendix; `short` has no slot codes; the state-of-the-art cells are "–" except M03; no M12 section.
- linkedin.txt links to https://nao-ki-mura.com/r/linkedin/reviews/alternative-visual-units-for-an-optimized-phoneme-based-lipreading-system and matches the review. It inherits findings 1 (the "level with the best" line) and 7 ("built from the same test folds", which is supported). Update its first bullet if finding 1 changes the standing.

Count: 10 findings (2 major, 8 minor).

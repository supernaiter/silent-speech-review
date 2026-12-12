Evaluator: a language model separate from the writer

# Evaluation: EEG-Based Multiword Imagined Speech Classification for Persian Words (doi-10.1155-2022-8333084)

Sources checked: the target text in papers/doi-10.1155-2022-8333084/source/sc_text.txt and jats.xml (Abstract, Secs. 2.1.3, 2.4-2.6, 3.1.2, 3.3.1-3.3.3, 4, 5, Table 6, reference list); Nguyen et al. (papers/doi-10.1088-1741-2552-aa8235); Alsaleh 2019 thesis (oa-W2975100131, Sec. 5.3.3); Van Dyck and Van Hulle 2026 (doi-10.21203-rs.3.rs-9694892-v1, Abstract, Results, Table 2, Methods); Cooney et al. 2020 (doi-10.3390-s20164629); Panachakel et al. 2019/2020 (arxiv-2003.10433); Jahangiri and Sepulveda 2018 (doi-10.1007-s10916-018-1137-9); Mohanchandra and Saha 2016; the two audit files; Crossref for refs. 3, 8, 10, 11.

What holds:
- Modes are described correctly. Long-time = "all instances of a class in whole database are involved" (Sec. 2.6), per participant over that participant's 10 records (5 sessions x 2 parts, Sec. 2.1.3), 32.0 +/- 2.1 for seven classes (Table 6). Mixed-time = "samples of every class are taken from a different record" (Sec. 2.6), 88.2 +/- 4.8, averaged over 100 random permutations per subject (Sec. 3.3.3). Chance 14.3% is the paper's own figure (Sec. 4).
- Van Dyck and Van Hulle 2026 is characterized correctly: seven public plus two in-house datasets, subject-specific nested 5x5 CV, pairwise balanced accuracy, within-category "mostly at or near chance", best 62.7% on BCI 2020. Label [later] is right.
- Lee et al. 2021 at 45.00% (six Coretto words) is correct and [concurrent] is right (TNSRE online July 2021, target 19 January 2022).
- Nguyen 50.1 +/- 3.5% for three short words (Table 2) and its quote "the accuracy dropped to the chance level" are correct; Alsaleh 71.65% vs 62.94% and the calc (8.71 points, 12%) are correct.
- M06 17 of 31: the 31 classified priors in the audit sum correctly (17 shallow, 12 neural network, 2 both). The arithmetic and denominator are sound (but see finding 5).
- M12 `behind`: the ">=3 comparable earlier works, best read" condition is met (Min 2016, Yoshimura 2016, Nguyen 2017, Rezazadeh Sereshkeh 2018 interleave all classes; Nguyen read), and the recording-time confound was published before the target (Porbadnigk 2009, Nguyen 2017). The verdict is justified as a protocol judgment, since the paper's design never interleaves words from different tests in any mode. The M12 section is legitimate under rule 10: it undoes a named conclusion (the mixed-time headline and the abstract comparison), and it is not a seeds point.
- DOIs of refs. 3, 8, 10, 11 match their titles in Crossref; the same-group ref. 29 (CSI Journal 2021, "Multi-class classification of Persian imagines words") exists in the target's reference list.

## Findings

1. **major. Standing misses closer and stronger multi-word priors, and the dismissal of the abstract claim relies on that gap.**
   Text at fault (Verdict): "beside an earlier 50.1% for three short words recorded in random order (chance 33.3%) [[2]] and a [concurrent] 45.00% for six imagined Spanish words [[3]]" and "Table 6 shows that the abstract's claim of results comparable with the best earlier ones does not hold." Also `standing.prior_best` in verdict.json.
   Evidence: Cooney et al. 2020 (Sensors 20:4629, August 2020, prior, already in this review's own M06 population as doi-10.3390-s20164629) reports six imagined Spanish words (Coretto) at 24.97% with chance 16.67% under nested CV ("words: 24.97%, ... chance: 16.67%"). That is the closest prior six-word figure, and the target's long-time 32.0% (seven classes, chance 14.3%) is not below it. Panachakel et al. 2019 (INDICON, target ref. 35, also in the population) reports 57.15% on the 11 KaraOne prompts (chance about 9%). The target compares itself with this result in Sec. 4. The target's long-time word-pair 59.5% sits next to Cooney et al. 2019 word pairs on the same Coretto data at 57.80-62.37% (target Sec. 4, ref. 33). So the abstract sentence "even in the worst case of the long-time mode ... comparable with the best reported results" is roughly supported for the long-time mode. What fails is the mixed-time comparison with AlSaleh 87.4% and the use of 88-97% figures. Table 6 alone does not refute the claim.
   Fix: Add Cooney et al. 2020 (24.97%, six words, chance 16.67%, nested CV) as the closest prior in the first Verdict sentence and in `standing.prior_best`. Mention Panachakel 57.15% (11 prompts) with its condition. Narrow the last Verdict sentence to: the claim holds only for the long-time mode; the mixed-time figures that the authors compare with AlSaleh et al. (Sec. 4) measure recording separation, not words.

2. **major. M12 usual-approach count leaves out a blocked prior in the review's own population and treats a selective sample as the field default.**
   Text at fault: "Of 5 earlier decoders whose trial order was checked, 4 interleave every class within each recording block (Appendix)" and the table cell "All classes interleaved within each block, of 5 earlier decoders checked (4)".
   Evidence: Jahangiri and Sepulveda 2018 (J Med Syst, doi 10.1007/s10916-018-1137-9) is one of the 17 shallow decoders in this review's M06 population. Its methods state "4 recording runs ... each containing 30 trials of only one class", and it argues for block recording, so its order is established. The published M12 topic table already records it as "each run holds one class". Three more blocked priors are known from quoted descriptions in the Appendix: González-Castañeda 2017, AlSaleh 2018, and Wester/Porbadnigk. The field was split; it did not default to interleaving. `behind` still stands because 4 interleaved priors exist and the confound was published (Porbadnigk 2009, Nguyen 2017). The "usual approach" wording and count are still wrong.
   Fix: Report "of 6 earlier decoders with order established, 4 interleave all classes, 1 records one class per run (Jahangiri and Sepulveda 2018), 1 compares both (Alsaleh 2019); 3 more cited priors are blocked by their quoted descriptions". Base the verdict on the known temporal confound, not on interleaving being the default. Update slots.json `field`, the audit decisions and extra.json to match.

3. **minor. "Interleaved word pairs are its weakest at 50-60%" generalizes one record.**
   Text at fault (Verdict and M12 note): "the paper's own interleaved word pairs are its weakest at 50-60% (Sec. 3.1.2)".
   Evidence: The 50-60% band is for "record no. 7 of subject no. 1" (Sec. 3.1.2(1), Fig. 11(a)), and five classifiers fall in that band, of which three are the within-test pairs. Across all records the paper gives only an average (74.2 +/- 20.1).
   Fix: "in the one record the paper details (subject 1, record 7), the three within-test word pairs are among the five weakest, at 50-60% (Sec. 3.1.2)".

4. **minor. "In every mode" overstates the evidence.**
   Text at fault: "in every mode pairs recorded apart score higher than pairs recorded together (Secs. 3.1.2, 3.2.1, 3.3.1)".
   Evidence: The paper shows this for short-time (Sec. 3.1.2(1), 3.3.1) and long-time (Sec. 3.1.2(2): "The smallest accuracies belonged to the same classifiers working on words which were paired in tests"). In mixed-time mode every pair is recorded apart by construction, so no within-recording pair exists to compare.
   Fix: "in the short-time and long-time modes".

5. **minor. M06 usual approach pools 1997-2021 and hides the shift at the target's time.**
   Text at fault: "Of 31 classified earlier decoders, 17 use hand-crafted features with a shallow classifier and 12 a neural network".
   Evidence: In the audit's own labels, the 2019 to mid-2021 priors are 7 shallow (Nguyen 2019, Alsaleh 2019, Tottrup 2019, Kim 2020, Pawar 2020, Li 2020, Lee 2020 drone), 12 neural network and 2 both. At the target's time, neural networks were the more frequent design. Several of the 15 unclassified cited priors could be labelled from the target's own descriptions (DaSalla 2009, Wang 2013, Brigham and Kumar 2010: shallow; Cooney 2019: CNN). The rules require the usual approach to be judged at the target's time.
   Fix: Add the time split ("since 2019: 7 shallow, 12 neural network, 2 both, of 21") and keep `standard`, since both families were common.

6. **minor. M06 "State of the art" line is not the state of the art today.**
   Text at fault: "on six imagined Spanish words the [concurrent] figure is 45.00% with 5-fold cross-validation (Lee et al., 2021)".
   Evidence: A state-of-the-art line must give the best result now for the same task. A concurrent 2021 figure on another dataset is neither "now" nor the same task. The table cell is "–", which disagrees with the prose.
   Fix: Say that no decoder reports on these recordings and keep "–". Alternatively, give the best later Coretto six-word result with its conditions and mark it as a different dataset.

7. **minor. Wrong section location for Nguyen et al.**
   Text at fault: "their blocked reconstruction reached 99.3% for three vowels, which they call \"erroneously optimistic\" (Sec. 5)".
   Evidence: Both the 99.3% and "erroneously optimistic" are in Sec. 6.1 ("Comparing with previous approaches in the literature") of Nguyen et al.
   Fix: "(Sec. 6.1)".

8. **minor. The Alsaleh comparison omits a confound the source shows.**
   Text at fault: "Alsaleh reports 71.65% for five words within one block per word and 62.94% once two blocks per word are mixed".
   Evidence: Alsaleh Sec. 5.3.3 compares 62.94% with 270 training trials (mouse-click data, Table 5.5) against 71.65% with 175 trials (Table 5.1). The two figures come from different trial sets, not one manipulated dataset.
   Fix: Add "(different trial sets, 175 and 270 training trials)" or weaken the sentence to "lower".

9. **minor. The mode descriptions omit that no mode tests on held-out recordings.**
   Text at fault (Verdict): "with all ten recordings pooled per class and 88.2% when every class comes from a different recording".
   Evidence: Sec. 2.5 says instances are "randomly divided" about 70/30 in every mode, so test instances share recordings with training instances even in long-time mode. The Questions section asks about this, but the Verdict reads as if long-time were a cross-recording test. "Ten recordings" means ten per participant.
   Fix: "with a participant's ten recordings pooled per class (random 70/30 instance splits, so test trials share recordings with training trials)".

Format and citations: English only; no banned or pipeline words before the Appendix or in verdict.json and extra.json; body (Verdict to Appendix) 6,932 characters, within 2,500-7,000 but at the cap; `short` has no slot codes; state-of-the-art table cells are "–" except M12, which is the same task (pairwise imagined-word discrimination) with conditions named. Refs. 2-11 match their titles and venues. Ref. 2 is labelled 2018 (issue year) while the text and standing treat it as 2017 (first online); this is acceptable but could be stated once.

Count: 9 findings (2 major, 7 minor).

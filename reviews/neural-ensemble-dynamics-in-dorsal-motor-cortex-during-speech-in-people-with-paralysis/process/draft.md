# Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis

Stavisky, Willett, Wilson, Murphy, Rezaii, Avansino, Memberg, Miller, Kirsch, Hochberg, Ajiboye, Druckmann, Shenoy, Henderson. eLife 8:e46015, 2019. [doi:10.7554/eLife.46015](https://doi.org/10.7554/eLife.46015)

## Verdict

The decoding component [[1]](#ref-1) changes the recording site (M05) and is ahead there: none of the 20 intracranial speech decoders first public before 2018-06 reads penetrating arrays in dorsal arm/hand motor cortex (Appendix), and both participants decode above chance. The linear SVM (M06) and leave-one-trial-out evaluation within one session (M12) are standard. The site result is feasibility, not competitive accuracy: syllables reach 84.6% in T5 but 54.7% in T8, and the authors call the site likely suboptimal (Discussion). The strongest confound is the overt-speech window: features centred on the audio-marked onset include 125–5,000 Hz power, and no decoding control separates it from voice or movement artifact. The favorable comparison with ECoG [[2]](#ref-2), [[3]](#ref-3) uses different class sets and establishes no ranking.

## Against the field, component by component

### M05 Sensors: recording site

**Usual approach:** 15 of the 20 prior decoders use surface grids (slot-filled, Appendix), typically ECoG over ventral sensorimotor cortex [[2]](#ref-2), [[3]](#ref-3). The five penetrating-electrode reports use three implants: ventral premotor [[4]](#ref-4), [[5]](#ref-5), temporal and medial frontal depth microwires in 11 patients [[6]](#ref-6), and microneedles over ventral sensorimotor cortex [[7]](#ref-7). The paper reads two 96-electrode Utah arrays in the hand knob.

**State of the art:** Willett et al. (2023) [later] decode 50 attempted words at 94% from area 6v in one participant with ALS, better from the ventral than the dorsal 6v array, with area 44 below 12% [[8]](#ref-8): the ventral site the authors predicted (Discussion).

The only dorsal precedent is a 16-microwire surface microgrid over dorsal premotor cortex for phoneme-based cursor control in one patient [[9]](#ref-9); one ECoG study excluded electrodes at or above the hand knob [[3]](#ref-3), and micro-ECoG word decoding sat over face motor cortex [[10]](#ref-10). Whole-wiki full text has no speech work near "hand knob" or "dorsal motor cortex" before 2019 besides the target (Appendix); the group's conference report is [concurrent] [[11]](#ref-11). Repetition is two participants, one session per task, about 30 trials per class: enough to show signal, not its level; T8 is 35% below T5 (relative, inference). Verdict: ahead, on the existence of the signal, not on accuracy.

### M06 Processing and decoding: closed-set classifier

**Usual approach:** a linear classifier on a small closed set: SVM is mentioned in 9 and LDA in 8 of the 20 prior decoders (pattern match, Appendix). Read priors classify ten words at 48% [[10]](#ref-10), five vowels at 93% from pooled units [[6]](#ref-6) or 59% [[7]](#ref-7), and four phonemes plus rest at 75.5% (chance 26.4%) [[3]](#ref-3). The paper's linear SVM stays in this family.

**State of the art:** Willett et al. (2023) [later] decode 50 isolated attempted words at 94% on 1 s after the go cue [[8]](#ref-8), against 83.5% on eleven word classes in T5: higher accuracy on a set about 4.5 times larger (inference), without acoustic alignment, in a person who cannot speak intelligibly.

T5 (84.6% on ten classes, chance 10.1%) exceeds the read small-set priors with more classes; T8 (54.7%, 61.5%) does not exceed Ramsey et al. on five. The authors say the classifier was not heavily optimized (Methods). Verdict: standard.

### M12 Evaluation: test partition

**Usual approach:** k-fold cross-validation within one dataset, mentioned in 11 of the 20 prior decoders, leave-one-out in 4 (pattern match, Appendix); none of the three mentioning held-out sessions tests a closed-set classifier across sessions. The paper's leave-one-trial-out within each single-session dataset, chance from 101 label shuffles, is the usual design.

**State of the art:** Willett et al. (2023) [later] still cross-validate isolated words within one participant and move held-out testing to real-time sentences never seen in training [[8]](#ref-8).

Folds keep the test trial's other repetitions from the same session in training; two later T5 five-word sessions feed only the condition-invariant analysis (Fig. 4), so a possible held-out-session test is not reported. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted overt repetition | Prompted overt speech | – | standard |
| M02 Training-only supervision | None | None | – | standard |
| M03 Training and adaptation | Per-participant SVM fit | Per-participant fit | – | standard |
| M04 Use-time action | Overt speech | Overt speech | – | standard |
| M05 Sensors | Two Utah arrays, dorsal hand knob | Surface ECoG (of 20 decoders) (slot-filled 15) | [[8]](#ref-8) (2023): area 6v, 50 words 94% | ahead |
| M06 Processing and decoding | Linear SVM, 10-11 classes | Linear SVM/LDA (SVM mentions, of 20) (pattern match 9) | [[8]](#ref-8) (2023): 50 words 94% | standard |
| M07 Lexicon and LM | None, closed set | None, closed set | – | standard |
| M08 Output | Class label | Class label | – | standard |
| M09 Confirmation | None (offline) | Offline | – | not applicable |
| M10 Correction | None (offline) | Offline | – | not applicable |
| M11 Reference construction | Hand-marked acoustic onsets | Acoustic onsets | – | standard |
| M12 Evaluation | Leave-one-trial-out, one session | k-fold in one dataset (mentions, of 20) (pattern match 11) | [[8]](#ref-8) (2023): held-out sentences online | standard |
| M13 Device and cost | Chronic arrays, offline | Offline implant data | – | standard |

## Where the claims outrun the evidence

- Overt-speech window. Features span 0.5 s before to 0.5 s after the hand-marked acoustic onset (Fig. 3) and include 125–5,000 Hz HLFP power, which overlaps the voice band (inference). Sorted units modulate during speaking (13/22 in T5, Fig. 1) and prompt-epoch decoding is near chance (Fig. 3), but no decoding control (pre-onset window, spikes only, audio correlation) separates the decoded signal from voice or movement artifact.
- ECoG comparison. "Compare favorably" sets 10–11 classes against all-phoneme classification averaging 20.4% (chance 7.4%) [[2]](#ref-2) and five classes at 75.5% [[3]](#ref-3); class set, unit and task differ.
- Restoration framing. Both participants spoke aloud (Fig. 1); the authors call this a first step and leave non-vocalized speech to future work.
- Variability. One accuracy per dataset, no interval or seed (Fig. 3).

## What the field needs next

- M05: hand-knob and ventral arrays compared in one participant; Willett et al. [later] compared arrays only within 6v [[8]](#ref-8).
- M12: session-held-out decoding on the two T5 replication sessions (Fig. 4).
- M12: contamination controls for overt decoding.
- M06: go-cue-aligned decoding of non-vocalized attempts.

## Questions for the authors

- What accuracy do threshold crossings alone, or windows ending before acoustic onset, give?
- What does a classifier trained on T5-words reach on the five-word replication sessions?
- How does HLFP power correlate with the audio envelope?
- Were the SVM settings and 1 s window fixed before accuracy was computed?

## Appendix: literature search

- Population for all three topics: intracranial decoders of produced, attempted or imagined speech in the published intracranial tables (ledger pattern for an intracranial signal and a speech unit, hand-screened, versions merged), first public before 2018-06 by Crossref, arXiv or bioRxiv date; listening-only, review, mapping-only and non-speech studies removed: 20 decoders, all with full text. [concurrent] window 2018-06 to 2019-06. Design counts are full-text pattern matches with the reference list removed and count mentions unless marked slot-filled.
- M05, intracranial-speech-recording-site (new). Inclusion rule: the cortical site and electrode type the decoder reads: penetrating microelectrodes in dorsal arm/hand motor cortex versus ventral sensorimotor or premotor, temporal or medial-frontal sites, or surface grids; a dorsal electrode excluded from analysis does not count. Ledger counts: slot-filled 7,329 unique studies; pattern match 618 unique studies (all years). Over the 20: surface grids 15 (slot-filled); penetrating microelectrodes 5 reports from 3 implants; penetrating arrays in dorsal arm/hand cortex 0; dorsal recording used for speech decoding 1 (surface microgrid, [[9]](#ref-9)); mentions of dorsal hand-area terms 3, of ventral sensorimotor or premotor cortex 14. Whole-wiki full text, speech within a sentence of "hand knob", "arm/hand area" or "dorsal motor cortex": 138 folders, none first public before 2019 apart from the target's folders. Known-item recall 1.0. Read in full: [[4]](#ref-4), [[5]](#ref-5), [[9]](#ref-9), [[6]](#ref-6), [[7]](#ref-7), [[10]](#ref-10), [[3]](#ref-3), [[8]](#ref-8) (state of the art).
- M06, intracranial-speech-classifier-family (published table, appended). Inclusion rule: classifier family and class-set size of the reported decoding, over the 20. Ledger counts: slot-filled 7,345 unique studies; pattern match 618 unique studies. Mentions: SVM 9, LDA 8, naive Bayes 2, deep network 2, matched filter 1. Small closed sets of four to ten classes in the read priors [[10]](#ref-10), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3); full phoneme inventory [[5]](#ref-5), [[2]](#ref-2). Known-item recall 1.0. Read in full: those six and [[8]](#ref-8) (state of the art).
- M12, intracranial-speech-test-partition (published table, appended). Inclusion rule: how test data are separated from training data, over the 20. Ledger counts: slot-filled 6,960 unique studies; pattern match 618 unique studies. Mentions: k-fold 11, leave-one-out 4, held-out session or day 3. Known-item recall 1.0. Read in full: [[8]](#ref-8).

## References

Numbered by first citation. BibTeX in the same order and keys: [neural-ensemble-dynamics-in-dorsal-motor-cortex-during-speech-in-people-with-paralysis.bib](neural-ensemble-dynamics-in-dorsal-motor-cortex-during-speech-in-people-with-paralysis.bib).

1. <a id="ref-1"></a>Stavisky, S. D., Willett, F. R., Wilson, G. H., Murphy, B. A., Rezaii, P., Avansino, D. T., et al. “Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis.” *eLife*, 2019, 8, e46015. doi:[10.7554/eLife.46015](https://doi.org/10.7554/eLife.46015). Target. First public as bioRxiv 10.1101/505487 (2018-12-30); eLife version of record 2019-12-10. [wiki: doi-10.7554-elife.46015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.7554-elife.46015/article.md) [wiki: pmc-6954053-dorsalmcx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6954053-dorsalmcx/article.md) [wiki: pmc-6954053-t5t8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6954053-t5t8/article.md)
2. <a id="ref-2"></a>Mugler, E. M., Patton, J. L., Flint, R. D., Wright, Z. A., Schuele, S. U., Rosenow, J., et al. “Direct classification of all American English phonemes using signals from functional speech motor cortex.” *Journal of Neural Engineering*, 2014, 11(3), 035015. doi:[10.1088/1741-2560/11/3/035015](https://doi.org/10.1088/1741-2560/11/3/035015). Prior; ECoG comparator named by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/direct-classification-of-all-american-english-phonemes-using-signals-from-functional-speech-motor-co) [wiki: pmc-4097188-mugler](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4097188-mugler/article.md) [wiki: doi-10.1088-1741-2560-11-3-035015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-11-3-035015/article.md)
3. <a id="ref-3"></a>Ramsey, N. F., Salari, E., Aarnoutse, E. J., Vansteensel, M. J., Bleichner, M. G., Freudenburg, Z. V. “Decoding spoken phonemes from sensorimotor cortex with high-density ECoG grids.” *NeuroImage*, 2018, 180, 301-311. doi:[10.1016/j.neuroimage.2017.10.011](https://doi.org/10.1016/j.neuroimage.2017.10.011). Prior (online 2017-10); ECoG comparator named by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-phonemes-from-sensorimotor-cortex-with-high-density-ecog-grids) [wiki: pmc-6433278-hdecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6433278-hdecog/article.md)
4. <a id="ref-4"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). Prior; deciding prior for M05 (intracortical implant in ventral premotor cortex). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md)
5. <a id="ref-5"></a>Brumberg, J. S., Wright, E. J., Andreasen, D. S., Guenther, F. H., Kennedy, P. R. “Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex.” *Frontiers in Neuroscience*, 2011, 5, 65. doi:[10.3389/fnins.2011.00065](https://doi.org/10.3389/fnins.2011.00065). Prior; deciding prior for M05 and M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i) [wiki: doi-10.3389-fnins.2011.00065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2011.00065/article.md) [wiki: pmc-3096823-phoneme-intracortical](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phoneme-intracortical/article.md) [wiki: pmc-3096823-phonintent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phonintent/article.md)
6. <a id="ref-6"></a>Tankus, A., Fried, I., Shoham, S. “Structured neuronal encoding and decoding of human speech features.” *Nature Communications*, 2012, 3, 1015. doi:[10.1038/ncomms1995](https://doi.org/10.1038/ncomms1995). Prior; deciding prior for M05 and M06 (depth microwires, cited by the target). [wiki: doi-10.1038-ncomms1995](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-ncomms1995/article.md)
7. <a id="ref-7"></a>Ibayashi, K., Kunii, N., Matsuo, T., Ishishita, Y., Shimada, S., Kawai, K., et al. “Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex.” *Frontiers in Neuroscience*, 2018, 12, 221. doi:[10.3389/fnins.2018.00221](https://doi.org/10.3389/fnins.2018.00221). Prior; deciding prior for M05 (microneedles over ventral sensorimotor cortex); not cited by the target. [wiki: pmc-5895763-hybridvsmc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5895763-hybridvsmc/article.md)
8. <a id="ref-8"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Later (bioRxiv 10.1101/2023.01.21.524489); state of the art for M05, M06 and M12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
9. <a id="ref-9"></a>Leuthardt, E. C., Gaona, C., Sharma, M., Szrama, N., Roland, J., Freudenberg, Z., et al. “Using the electrocorticographic speech network to control a brain-computer interface in humans.” *Journal of Neural Engineering*, 2011, 8(3), 036004. doi:[10.1088/1741-2560/8/3/036004](https://doi.org/10.1088/1741-2560/8/3/036004). Prior; deciding prior for M05 (surface microgrid over dorsal premotor cortex); not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans) [wiki: pmc-3701859-ecognetwork](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3701859-ecognetwork/article.md) [wiki: doi-10.1088-1741-2560-8-3-036004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-3-036004/article.md)
10. <a id="ref-10"></a>Kellis, S., Miller, K., Thomson, K., Brown, R., House, P., Greger, B. “Decoding spoken words using local field potentials recorded from the cortical surface.” *Journal of Neural Engineering*, 2010, 7(5), 056007. doi:[10.1088/1741-2560/7/5/056007](https://doi.org/10.1088/1741-2560/7/5/056007). Prior; deciding prior for M05 and M06 (ten-word micro-ECoG classifier). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface) [wiki: doi-10.1088-1741-2560-7-5-056007](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-5-056007/article.md) [wiki: pmc-2970568-lfpwords](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2970568-lfpwords/article.md)
11. <a id="ref-11"></a>Stavisky, S. D., Rezaii, P., Willett, F. R., Hochberg, L. R., Shenoy, K. V., Henderson, J. M. “Decoding Speech from Intracortical Multielectrode Arrays in Dorsal “Arm/Hand Areas” of Human Motor Cortex.” *2018 40th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)*, 2018, 93-97. doi:[10.1109/EMBC.2018.8512199](https://doi.org/10.1109/EMBC.2018.8512199). Concurrent; same group; not cited by the target. [concurrent]

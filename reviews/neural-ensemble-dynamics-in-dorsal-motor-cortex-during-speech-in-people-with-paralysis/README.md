# Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis

Stavisky, Willett, Wilson, Murphy, Rezaii, Avansino, Memberg, Miller, Kirsch, Hochberg, Ajiboye, Druckmann, Shenoy, Henderson. eLife 8:e46015, 2019. [doi:10.7554/eLife.46015](https://doi.org/10.7554/eLife.46015)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Prompted overt repetition | Prompted overt speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | None | None |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Per-participant SVM fit | Per-participant fit |  | ● Standard (Unchanged.) |
| M04 Use-time act | Overt speech | Overt speech |  | ● Standard (Unchanged; attempted speech untested.) |
| M05 Sensing | Two Utah arrays, dorsal hand knob | Surface ECoG (of 21 decoders) | 16 of 21 | ▲ Ahead (No prior decoder reads penetrating dorsal arm/hand arrays; two participants.) |
| M06 Decoding | Linear SVM, 10-11 classes | Linear SVM/LDA (SVM mentions, of 21) | 9 of 21 | ● Standard (Same family as the field.) |
| M07 Runtime aids | None, closed set | None, closed set |  | ● Standard (Unchanged.) |
| M08 Output | Class label | Class label |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Offline |  | – Not applicable (Offline.) |
| M10 Correction | None (offline) | Offline |  | – Not applicable (Offline.) |
| M11 Eval reference | Hand-marked acoustic onsets | Acoustic onsets |  | ● Standard (No annotation reliability given.) |
| M12 Evaluation | Leave-one-trial-out, one session | k-fold in one dataset (mentions, of 21) | 11 of 21 | ● Standard (No held-out block or session.) |
| M13 Hardware & limits | Chronic arrays, offline | Offline implant data |  | ● Standard (Unchanged.) |

</details>

## Verdict

The decoding component [[1]](#ref-1) changes the recording site (M05) and is ahead there: the authors call the hand knob "an area not previously implicated in speech" (Abstract), and none of the 21 intracranial speech decoders first public before 2018-06 reads penetrating arrays in dorsal arm/hand cortex (Appendix). The linear SVM (M06) and leave-one-trial-out evaluation within one session (M12) are standard. The authors call it "only a first step" (Discussion), as syllable accuracy of 84.6% in T5 and 54.7% in T8 shows. The strongest confound is the overt-speech window: features around hand-marked acoustic onsets include 125–5,000 Hz power, and later work on the same arrays found contamination and onset bias [[2]](#ref-2). The favorable ECoG comparison [[3]](#ref-3), [[4]](#ref-4) uses different class sets and ranks nothing.

## Against the field, component by component

### M05 Sensors: recording site

**Usual approach:** 16 of the 21 prior decoders use surface grids (slot-filled, Appendix), typically ECoG over ventral sensorimotor cortex [[3]](#ref-3), [[4]](#ref-4). The five penetrating-electrode reports use three implants: ventral premotor [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), temporal and medial frontal microwires with none in motor or premotor cortex [[8]](#ref-8), and microneedles over ventral sensorimotor cortex [[9]](#ref-9). The paper reads two Utah arrays in the hand knob, placed for arm and hand BCI use (Introduction).

**State of the art:** Willett et al. (2023) [later] decode 50 attempted words at 94% from area 6v in one participant with ALS, better from the ventral than the dorsal 6v array, with area 44 below 12% [[10]](#ref-10): the ventral site the authors predicted (Discussion).

The only dorsal precedent is a surface microgrid over dorsal premotor cortex in one patient [[11]](#ref-11); one ECoG grid excluded hand-knob electrodes [[4]](#ref-4). Whole-wiki full-text searches find no decoder near the hand knob or dorsal premotor cortex before 2019 besides the target (Appendix); the group's conference report is [concurrent] [[12]](#ref-12). The repetition rule is met by two participants × two tasks, every sound above shuffle chance (Fig. 3), with one session per task; later pre-voice decoding on the same T5 arrays, 34.8% over 18 classes [[2]](#ref-2), supports the signal's existence. The authors note worse decoding in T8 and judge remapping after tetraplegia unlikely but open (Discussion). Verdict: ahead, on existence, not accuracy.

### M06 Processing and decoding: classifier

**Usual approach:** a trained linear classifier: SVM and LDA are each mentioned in 9 of the 21 prior decoders (pattern match, Appendix). Read priors classify ten words at 48% by nearest centroid [[13]](#ref-13), five vowels at 93% from pooled units [[8]](#ref-8) or 59% [[9]](#ref-9), and four phonemes plus rest at 75.5% (chance 26.4%) [[4]](#ref-4). The paper's SVM stays in this family.

**State of the art:** Willett et al. (2023) [later] decode 50 isolated attempted words at 94% with Gaussian naive Bayes on threshold crossings 0–1000 ms after the go cue [[10]](#ref-10), against 83.5% on eleven word classes in T5. The classifier is simpler, so the gap reflects site, participant and task (M05, M04), not M06.

Against the one prior of similar size, ten words at 48% [[13]](#ref-13), both participants' word accuracy is higher (83.5%, 61.5%); smaller class sets do not rank. The authors say the classifier was not heavily optimized (Methods). Verdict: standard.

### M12 Evaluation: test partition

**Usual approach:** k-fold cross-validation within one dataset, mentioned in 11 of the 21 prior decoders, leave-one-out in 4 (pattern match, Appendix). The three mentioning sessions cross-validate within a recording date [[7]](#ref-7), pool units from sessions on different days [[8]](#ref-8), or test continuous formants online [[5]](#ref-5); none tests a closed-set classifier across sessions. The paper's leave-one-trial-out, chance from 101 label shuffles, is the usual design.

**State of the art:** Willett et al. (2023) [later] cross-validate isolated words too, and test real-time sentences never seen in training [[10]](#ref-10).

Two later T5 five-word sessions feed only the condition-invariant analysis (Fig. 4); no held-out-session test is reported. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted overt repetition | Prompted overt speech | – | standard |
| M02 Training-only supervision | None | None | – | standard |
| M03 Training and adaptation | Per-participant SVM fit | Per-participant fit | – | standard |
| M04 Use-time action | Overt speech | Overt speech | – | standard |
| M05 Sensors | Two Utah arrays, dorsal hand knob | Surface ECoG (of 21 decoders) (slot-filled 16) | [[10]](#ref-10) (2023): area 6v, 50 words 94% | ahead |
| M06 Processing and decoding | Linear SVM, 10-11 classes | Linear SVM/LDA (SVM mentions, of 21) (pattern match 9) | [[10]](#ref-10) (2023): 50 words 94% (site, not classifier) | standard |
| M07 Lexicon and LM | None, closed set | None, closed set | – | standard |
| M08 Output | Class label | Class label | – | standard |
| M09 Confirmation | None (offline) | Offline | – | not applicable |
| M10 Correction | None (offline) | Offline | – | not applicable |
| M11 Reference construction | Hand-marked acoustic onsets | Acoustic onsets | – | standard |
| M12 Evaluation | Leave-one-trial-out, one session | k-fold in one dataset (mentions, of 21) (pattern match 11) | [[10]](#ref-10) (2023): held-out sentences online | standard |
| M13 Device and cost | Chronic arrays, offline | Offline implant data | – | standard |

## Where the claims outrun the evidence

- Acoustic contamination. Features include 125–5,000 Hz HLFP power (Fig. 3). Prompt-epoch decoding near chance with loudspeaker playback and the breathing analysis against micromotion (Fig. 2) are the authors' partial controls; the speaker's own voice is untested. Later work on the same arrays found audio-correlated power on medial-array electrodes and a tuning-fork artifact, and lost accuracy with re-referencing, 29.3% to 25.8% [[2]](#ref-2); contamination recurs across intracortical and ECoG datasets [[14]](#ref-14).
- Onset alignment. Windows sit on hand-marked acoustic onsets (Fig. 3); realigning to neural onsets cost 12.9% relative in the later study [[2]](#ref-2). The 84.6% and 83.5% levels carry an unmeasured share of both.
- ECoG comparison. "Compare favorably" sets 10–11 classes against all phonemes at 20.4% (chance 7.4%) [[3]](#ref-3) and five classes at 75.5% [[4]](#ref-4).
- Variability. Accuracies carry no interval (Fig. 3).

## What the field needs next

- M05: hand-knob and ventral arrays in one participant; [[10]](#ref-10) compared only within 6v.
- M12: session-held-out decoding on the two T5 replication sessions (Fig. 4).
- M06: go-cue-aligned decoding of non-vocalized attempts.

## Questions for the authors

- What accuracy do threshold crossings alone, or windows ending before acoustic onset, give?
- What does a classifier trained on T5-words reach on the five-word replication sessions?
- How does HLFP power correlate with the audio envelope?
- Were SVM settings and window fixed in advance?

## Appendix: literature search

- Population for all three topics: intracranial decoders of produced, attempted or imagined speech in the published intracranial tables (ledger pattern for an intracranial signal and a speech unit, hand-screened, versions merged), first public before 2018-06 by Crossref, arXiv or bioRxiv date, plus Bouchard et al. 2014 (vowel-acoustics decoding, same design as Conant et al. 2018); listening-only, review, mapping-only and non-speech studies removed: 21 decoders, all with full text. Matthews 2012 reanalyses the Brumberg et al. participant and counts as a separate report of one implant. [concurrent] window 2018-06 to 2019-06. Design counts are full-text pattern matches with the reference list removed and count mentions unless marked slot-filled.
- M05, intracranial-speech-recording-site (new). Inclusion rule: the cortical site and electrode type the decoder reads: penetrating microelectrodes in dorsal arm/hand motor cortex versus ventral sensorimotor or premotor, temporal or medial-frontal sites, or surface grids; a dorsal electrode excluded from analysis does not count. Ledger counts: slot-filled 7,329 unique studies; pattern match 618 unique studies (all years). Over the 21: surface grids 16 (slot-filled); penetrating microelectrodes 5 reports from 3 implants; penetrating arrays in dorsal arm/hand cortex 0; dorsal recording used for speech decoding 1 (surface microgrid, [[11]](#ref-11), found by reading); mentions of dorsal hand-area terms 3, of ventral sensorimotor or premotor cortex 15. Whole-wiki full text, speech within a sentence of "hand knob", "arm/hand area" or "dorsal motor cortex": 138 folders, none first public before 2019 apart from the target's folders. Widened to "dorsal premotor", "dorsal precentral", "area 6d" or "PMd" over the 2,470 texts first public in 2018 or earlier: 6 hits, all imaging, perception or review papers. Known-item recall 1.0. Read in full: [[5]](#ref-5), [[6]](#ref-6), [[11]](#ref-11), [[8]](#ref-8), [[9]](#ref-9), [[13]](#ref-13), [[4]](#ref-4), [[2]](#ref-2) ([later]), [[10]](#ref-10) (state of the art).
- M06, intracranial-speech-classifier-family (published table, appended). Inclusion rule: classifier family of the reported decoding, over the 21. Ledger counts: slot-filled 7,345 unique studies; pattern match 618 unique studies. Mentions: SVM 9, LDA 9, naive Bayes 2, deep network 2, matched filter 1. Class sets read: four to ten classes [[13]](#ref-13), [[8]](#ref-8), [[9]](#ref-9), [[4]](#ref-4); full phoneme inventory [[6]](#ref-6), [[3]](#ref-3). Known-item recall 1.0. Read in full: those six and [[10]](#ref-10) (state of the art).
- M12, intracranial-speech-test-partition (published table, appended). Inclusion rule: how test data are separated from training data, over the 21. Ledger counts: slot-filled 6,960 unique studies; pattern match 618 unique studies. Mentions: k-fold 11, leave-one-out 4, held-out session or day 3 (all three read). Known-item recall 1.0. Read in full: [[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5), [[2]](#ref-2) and [[14]](#ref-14) ([later], confound evidence), [[10]](#ref-10).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Stavisky, S. D., Willett, F. R., Wilson, G. H., Murphy, B. A., Rezaii, P., Avansino, D. T., et al. “Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis.” *eLife*, 2019, 8, e46015. doi:[10.7554/eLife.46015](https://doi.org/10.7554/eLife.46015). Target. First public as bioRxiv 10.1101/505487 (2018-12-30); eLife version of record 2019-12-10. [wiki: doi-10.7554-elife.46015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.7554-elife.46015/article.md) [wiki: pmc-6954053-dorsalmcx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6954053-dorsalmcx/article.md) [wiki: pmc-6954053-t5t8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6954053-t5t8/article.md)
2. <a id="ref-2"></a>Wilson, G. H., Stavisky, S. D., Willett, F. R., Avansino, D. T., Kelemen, J. N., Hochberg, L. R., et al. “Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus.” *Journal of Neural Engineering*, 2020, 17(6), 066007. doi:[10.1088/1741-2552/abbfef](https://doi.org/10.1088/1741-2552/abbfef). Later (bioRxiv 10.1101/2020.06.30.180935); same group, same T5 arrays; confound tests for M12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-english-from-intracortical-electrode-arrays-in-dorsal-precentral-gyrus) [wiki: doi-10.1088-1741-2552-abbfef](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abbfef/article.md) [wiki: pmc-8293867-dorsal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8293867-dorsal/article.md)
3. <a id="ref-3"></a>Mugler, E. M., Patton, J. L., Flint, R. D., Wright, Z. A., Schuele, S. U., Rosenow, J., et al. “Direct classification of all American English phonemes using signals from functional speech motor cortex.” *Journal of Neural Engineering*, 2014, 11(3), 035015. doi:[10.1088/1741-2560/11/3/035015](https://doi.org/10.1088/1741-2560/11/3/035015). Prior; ECoG comparator named by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/direct-classification-of-all-american-english-phonemes-using-signals-from-functional-speech-motor-co) [wiki: pmc-4097188-mugler](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4097188-mugler/article.md) [wiki: doi-10.1088-1741-2560-11-3-035015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-11-3-035015/article.md)
4. <a id="ref-4"></a>Ramsey, N. F., Salari, E., Aarnoutse, E. J., Vansteensel, M. J., Bleichner, M. G., Freudenburg, Z. V. “Decoding spoken phonemes from sensorimotor cortex with high-density ECoG grids.” *NeuroImage*, 2018, 180, 301-311. doi:[10.1016/j.neuroimage.2017.10.011](https://doi.org/10.1016/j.neuroimage.2017.10.011). Prior (online 2017-10); ECoG comparator named by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-phonemes-from-sensorimotor-cortex-with-high-density-ecog-grids) [wiki: pmc-6433278-hdecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6433278-hdecog/article.md)
5. <a id="ref-5"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). Prior; deciding prior for M05 (intracortical implant in ventral premotor cortex). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md)
6. <a id="ref-6"></a>Brumberg, J. S., Wright, E. J., Andreasen, D. S., Guenther, F. H., Kennedy, P. R. “Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex.” *Frontiers in Neuroscience*, 2011, 5, 65. doi:[10.3389/fnins.2011.00065](https://doi.org/10.3389/fnins.2011.00065). Prior; deciding prior for M05 and M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i) [wiki: doi-10.3389-fnins.2011.00065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2011.00065/article.md) [wiki: pmc-3096823-phoneme-intracortical](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phoneme-intracortical/article.md) [wiki: pmc-3096823-phonintent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phonintent/article.md)
7. <a id="ref-7"></a>Matthews, B. A. “Probabilistic Modeling of Neural Data for Analysis and Synthesis of Speech.” *PhD dissertation, Georgia Institute of Technology*, 2012. <https://repository.gatech.edu/items/17aa47ee-38bf-46e7-874c-a225089ba5ce> Prior; same participant and implant as Brumberg et al. (2011); M12 held-out-session mention. [wiki: gatech-matthews-201212-phd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/gatech-matthews-201212-phd/article.md)
8. <a id="ref-8"></a>Tankus, A., Fried, I., Shoham, S. “Structured neuronal encoding and decoding of human speech features.” *Nature Communications*, 2012, 3, 1015. doi:[10.1038/ncomms1995](https://doi.org/10.1038/ncomms1995). Prior; deciding prior for M05 and M06 (depth microwires, cited by the target). [wiki: doi-10.1038-ncomms1995](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-ncomms1995/article.md)
9. <a id="ref-9"></a>Ibayashi, K., Kunii, N., Matsuo, T., Ishishita, Y., Shimada, S., Kawai, K., et al. “Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex.” *Frontiers in Neuroscience*, 2018, 12, 221. doi:[10.3389/fnins.2018.00221](https://doi.org/10.3389/fnins.2018.00221). Prior; deciding prior for M05 (microneedles over ventral sensorimotor cortex); not cited by the target. [wiki: pmc-5895763-hybridvsmc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5895763-hybridvsmc/article.md)
10. <a id="ref-10"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Later (bioRxiv 10.1101/2023.01.21.524489); state of the art for M05, M06 and M12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
11. <a id="ref-11"></a>Leuthardt, E. C., Gaona, C., Sharma, M., Szrama, N., Roland, J., Freudenberg, Z., et al. “Using the electrocorticographic speech network to control a brain-computer interface in humans.” *Journal of Neural Engineering*, 2011, 8(3), 036004. doi:[10.1088/1741-2560/8/3/036004](https://doi.org/10.1088/1741-2560/8/3/036004). Prior; deciding prior for M05 (surface microgrid over dorsal premotor cortex); not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans) [wiki: pmc-3701859-ecognetwork](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3701859-ecognetwork/article.md) [wiki: doi-10.1088-1741-2560-8-3-036004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-3-036004/article.md)
12. <a id="ref-12"></a>Stavisky, S. D., Rezaii, P., Willett, F. R., Hochberg, L. R., Shenoy, K. V., Henderson, J. M. “Decoding Speech from Intracortical Multielectrode Arrays in Dorsal “Arm/Hand Areas” of Human Motor Cortex.” *2018 40th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)*, 2018, 93-97. doi:[10.1109/EMBC.2018.8512199](https://doi.org/10.1109/EMBC.2018.8512199). Concurrent; same group; not cited by the target. [concurrent]
13. <a id="ref-13"></a>Kellis, S., Miller, K., Thomson, K., Brown, R., House, P., Greger, B. “Decoding spoken words using local field potentials recorded from the cortical surface.” *Journal of Neural Engineering*, 2010, 7(5), 056007. doi:[10.1088/1741-2560/7/5/056007](https://doi.org/10.1088/1741-2560/7/5/056007). Prior; deciding prior for M05 and M06 (ten-word micro-ECoG classifier). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface) [wiki: doi-10.1088-1741-2560-7-5-056007](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-5-056007/article.md) [wiki: pmc-2970568-lfpwords](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2970568-lfpwords/article.md)
14. <a id="ref-14"></a>Roussel, P., Le Godais, G., Bocquelet, F., Palma, M., Hongjie, J., Zhang, S., et al. “Observation and assessment of acoustic contamination of electrophysiological brain signals during speech production and sound perception.” *Journal of Neural Engineering*, 2020, 17(5), 056028. doi:[10.1088/1741-2552/abb25e](https://doi.org/10.1088/1741-2552/abb25e). Later (bioRxiv 10.1101/722207); acoustic contamination in ECoG and intracortical recordings. [later] [wiki: jne-17-abb25e-acoustic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/jne-17-abb25e-acoustic/article.md)

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`triage.md`](triage.md): how each evaluation finding was checked against the sources and resolved
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M05/intracranial-speech-recording-site.csv`](../../components/M05/intracranial-speech-recording-site.csv): M05 topic "intracranial-speech-recording-site", every candidate paper with its decision (7329 slot-filled, 618 pattern match, usual design in 16, 9 read in full)
- [`components/M06/intracranial-speech-classifier-family.csv`](../../components/M06/intracranial-speech-classifier-family.csv): M06 topic "intracranial-speech-classifier-family", every candidate paper with its decision (7345 slot-filled, 618 pattern match, usual design in 14, 4 read in full)
- [`components/M12/intracranial-speech-test-partition.csv`](../../components/M12/intracranial-speech-test-partition.csv): M12 topic "intracranial-speech-test-partition", every candidate paper with its decision (6960 slot-filled, 618 pattern match, usual design in 132, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method](../a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method/) (2019). Needs-oriented prompt text (M11) is behind: designed, phoneme-balanced patient corpora with recognition results predate it. The claimed SSR gain has no test set or numbers (M12).
- [Decoding Imagined Speech using Wavelet Features and Deep Neural Networks](../decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks/) (2019). Channel-as-sample DNN with a vote (M06) is standard: no ablation, shared with the group's [concurrent] ref. [10]. Evaluation (M12) is behind: no chance, spread or separate selection data.
- [Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts](../deep-learning-the-eeg-manifold-for-phonological-categorization-from-active-thoughts/) (2019). Decoder (M06) standard: covariance input and CNN-LSTM-autoencoder hierarchy are the group's AAAI-19 design. Evaluation (M12) behind: no chance reference for the LOSO results.
- [Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices](../generating-natural-intelligible-speech-from-brain-activity-in-motor-premotor-and-inferior-frontal-co/) (2019). Unit selection (M06) and own-voice concatenation (M08) are standard: an EMG design new to ECoG, never compared on its folds; 4-choice test (M12) on 30 best words; naturalness unmeasured.
- [Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG](../hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg/) (2019). M06 standard: deep CNN+LSTM hierarchy absent from 14 priors but unablated, on the baseline's covariance input. M12 behind: one validation split vs copied 10-fold baselines, no spread or chance.
- [Online classification of imagined speech using functional near-infrared spectroscopy signals](../online-classification-of-imagined-speech-using-functional-near-infrared-spectroscopy-signals/) (2019). Ahead on M04: one online decoder separates covert yes, no and rest, unlike five earlier imagined-speech BCIs, at a binary-level information rate; feedback and evaluation standard.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

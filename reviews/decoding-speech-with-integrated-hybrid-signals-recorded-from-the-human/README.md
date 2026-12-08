# Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex

Ibayashi, Kunii, Matsuo, Ishishita, Shimada, Kawai, Saito. Frontiers in Neuroscience 12:221, 2018. [doi:10.3389/fnins.2018.00221](https://doi.org/10.3389/fnins.2018.00221)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | O v e r t   c u e d   s y l l a b l e s | No separate training action |  | ● Standard (Usual practice.) |
| M02 Teacher signal | N o n e ;   c u e   l a b e l s | None |  | ● Standard (Usual practice.) |
| M03 Train / calibrate | P e r   s u b j e c t | Per-subject training |  | ● Standard (Selection scope is judged under M12.) |
| M04 Use-time act | O v e r t ,   c u e - l o c k e d   0 - 6 0 0   m s | Overt cued speech |  | ● Standard (Cue-locked, not voice-onset-locked; authors concede it.) |
| M05 Sensing | H y b r i d   a r r a y :   6   m i c r o n e e d l e s ,   3   s u r f a c e   c o n t a c t s | Surface field potentials only, 19 prior | 15 of 19 | ● Standard (No prior device records units and field potentials together; extra scales not shown to add accuracy.) |
| M06 Decoding | S p i k e   a n d   b a n d - p o w e r   f e a t u r e s   c o n c a t e n a t e d ;   S L R | One signal scale per decoder, 19 prior | 19 of 19 | ● Standard (Fusion new among intracranial speech decoders; paired tests on Table 2 do not show the gain.) |
| M07 Runtime aids | N o n e ;   5   v o w e l s | None, closed set |  | ● Standard (Usual practice.) |
| M08 Output | V o w e l   l a b e l   p e r   t r i a l | Class label |  | ● Standard (Usual practice.) |
| M09 Confirmation | N o n e   ( o f f l i n e ) | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | N o n e   ( o f f l i n e ) | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | C u e   l a b e l | Cue label |  | ● Standard (Usual practice.) |
| M12 Evaluation | W h o l e - d a t a   s e l e c t i o n ;   b e s t   o f   7   p e r   s u b j e c t | Selection off scored trials, 8 prior | 4 of 8 | ▼ Behind (Best comparable work keeps selection inside training; the target selects on all trials and reports a per-subject maximum.) |
| M13 Hardware & limits | A c u t e   i m p l a n t ,   6   p a t i e n t s | Acute clinical implant |  | ● Standard (Chronic stability of needles and surface contacts untested (authors).) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the sensor (M05) and the decoder input (M06): one 7 x 13 mm array records unit spikes and LFP from six microneedles and ECoG from three surface contacts, concatenated into one sparse logistic regression. Neither design appears among 19 prior intracranial speech decoders (Appendix), yet both are standard, not ahead: the evaluation (M12) is behind and the gain is not shown. Selection ran on all trials before the split, a bias the authors concede. The reported "paired" t values reproduce unpaired tests on Table 2; paired, the three-scale decoder does not beat ECoG or LFP alone (inference). The headline 59% averages each subject's best of seven combinations, and against each subject's best single scale the fixed three-scale decoder gains 7.0 points (inference) and loses in two of six subjects (Table 2).

## Against the field, component by component

### M05 Sensors: unit, LFP and ECoG scales on one array

**Usual approach:** 15 of 19 prior intracranial speech decoders recorded surface field potentials only; the other 4 used penetrating microelectrodes and decoded unit spikes only; none recorded both from one device (Appendix).

**State of the art:** Tankus et al. (2012) reached 93% on five vowels (20% chance, sixfold cross-validation) under other conditions: beep-cued repetition, speech-onset bins, 606 units from medial-frontal and temporal sites pooled over 11 patients [[2]](#ref-2). Here units give 37.7%, LFP 40.7% and ECoG 41.0%, from 41 units over eight arrays placed where clinical grids left room (Discussion).

Penetrating-electrode priors decoded spikes only, e.g. from a stream filtered "beyond the LFP range" [[3]](#ref-3). Later Utah-array decoders added high-band power, not a surface scale [[4]](#ref-4), [[5]](#ref-5). The device is new; its value is unshown. Verdict: standard.

### M06 Decoder input: concatenated spike and spectral features

**Usual approach:** one signal scale per decoder in all 19 prior studies: field-potential power in 15, spike counts in 4 (Appendix).

**State of the art:** by this rule Willett et al. (2023) [later] fuse threshold crossings and spike band power: attempted speech, one participant with ALS, 9.1% word error rate on 50 words and 23.8% on 125,000 words with a language model [[5]](#ref-5). Stavisky et al. (2019) [later] classify nine syllables plus silence at 84.6% (chance 10.1%) from threshold crossings and HLFP, one participant [[4]](#ref-4). Neither reports single-scale accuracy.

Spikes, multiunit activity and LFP had been combined for reach and grasp (by its title) [[6]](#ref-6); their claim to be first, scoped to vowels with ECoG, holds (Appendix). Their "paired" tests, uncorrected as they state (p = 0.032 and 0.029), match unpaired ones; paired, all three beat units (p = 0.019) but not ECoG (p = 0.076), LFP (p = 0.100) or each subject's best single scale (p = 0.23) (inference). Verdict: standard.

### M12 Evaluation: selection kept off scored trials

**Usual approach:** of 8 prior neural speech decoders with channel or feature selection, 4 keep it off the scored trials, 3 without Tankus et al. (Appendix). Best comparable work: Yoshimura et al. used SLR "without need for advance dimension reduction" with nested cross-validation [[7]](#ref-7); Tankus et al. trained "from the training set only, with no selection of the input neurons or their features" [[2]](#ref-2); Martin selected features in an inner loop [[8]](#ref-8).

**State of the art:** the table's latest entry (2026) selects MEG sensors on the training set only (chronological 70/30 split, binary, 7 participants): 85.8% with 7.4 sensors against 62.1% with all 203 [[9]](#ref-9). The target filters by F-statistic over all trials, then splits; about 110–220 of 2,000–3,900 dimensions would pass F > 2.5 by chance if independent (inference), and selection saw every held-out trial. Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt cued syllables | No separate training action | – | standard |
| M02 Training-only supervision | None; cue labels | None | – | standard |
| M03 Training and adaptation | Per subject | Per-subject training | – | standard |
| M04 Use-time action | Overt, cue-locked 0-600 ms | Overt cued speech | – | standard |
| M05 Sensors | Hybrid array: 6 microneedles, 3 surface contacts | Surface field potentials only, 19 prior (pattern match 15) | [[2]](#ref-2) (2012): 5 vowels, 606 pooled non-motor units, 93% | standard |
| M06 Processing and decoding | Spike and band-power features concatenated; SLR | One signal scale per decoder, 19 prior (pattern match 19) | [[5]](#ref-5) (2023): spikes + spike band power, 23.8% WER, 125k words | standard |
| M07 Lexicon and LM | None; 5 vowels | None, closed set | – | standard |
| M08 Output | Vowel label per trial | Class label | – | standard |
| M09 Confirmation | None (offline) | Offline | – | not applicable |
| M10 Correction | None (offline) | Offline | – | not applicable |
| M11 Reference construction | Cue label | Cue label | – | standard |
| M12 Evaluation | Whole-data selection; best of 7 per subject | Selection off scored trials, 8 prior (pattern match 4) | [[9]](#ref-9) (2026): training-set-only selection, binary MEG, 85.8% | behind |
| M13 Device and cost | Acute implant, 6 patients | Acute clinical implant | – | standard |

## Where the claims outrun the evidence

- The 30% binomial threshold (Fig. 5A) holds for one pre-specified decoder, not the best of seven (Fig. 5C).
- Per-subject best single scale averages 47.1%; the fixed three-scale 54.1% gains 7.0 points, 15% relative (inference). Subject 1 scores 50.0% with LFP and 42.0% with all three; Subject 2, 50.0% with ECoG and 44.0% (Table 2).
- The authors concede the whole-dataset selection bias and the arbitrary 100-dimension cap [[1]](#ref-1), yet the abstract keeps "simultaneous recording of multi-scale neuronal activities could raise decoding accuracy".
- The authors concede that hemisphere and unit count are confounded (Discussion); the same confound carries the fusion gain: S3 and S6, two arrays each, give 36 of its 42.3 summed points over the best single scale (Table 2) (inference).
- Subject 4's array is left in Tables 1–2 and the MNI list, right in the Results text and Fig. 4. Subject 5's accuracies are multiples of 1/45 (Table 2), consistent with mispronunciation exclusion, but the 30% threshold assumes 50 trials (inference).

## What the field needs next

- M12: selection, normalization and combination choice inside each training fold; a permutation null that repeats selection.
- M05: scales compared with feature counts equalized, so "more scales" is not "more features".
- M04: voice-onset alignment and acoustic-contamination controls, as Wilson et al. [later] ran [[10]](#ref-10).

## Questions for the authors

- Which test produced t = 2.50 for all three versus units?
- How many trials per subject entered cross-validation?
- Were normalization statistics computed on all trials or per training fold?

## Appendix: literature search

**Setting.** M05 and M06: decoders of produced, attempted or imagined speech content from intracranial recordings, first public before 2017-10 (target first public 2018-04, Frontiers in Neuroscience; no preprint); 2017-10 to 2018-10 [concurrent]. The published 40-study intracranial population (618 unique studies with keyword matches, each decided) gives 18 prior studies at the target time; Blakely et al. 2008 [[11]](#ref-11), in the target's reference list, makes 19. Spike and field scales exist only intracranially; fusion of non-neural channels is a different design. M12 uses the published neural-speech channel-selection population (EEG, MEG, ECoG, intracortical), because selection on scored trials is a property of the evaluation, not of the signal; the intracranial-only subset is also given.

**M05 intracranial-speech-electrode-scale** (published table, reused). Inclusion rule: setting above; design of interest: signal scales recorded during speech and whether units, depth field potentials and surface ECoG come from one device. Counts: slot-filled 7329 unique studies; keyword matches 618 unique studies. Of 19 prior studies: surface field potentials only 15 (micro-ECoG 1, Kellis et al. 2010 [[12]](#ref-12); high-resolution grid 1, Blakely et al. 2008); penetrating microelectrodes with unit spikes only 4 (Guenther 2009, Brumberg 2011, Matthews 2012, all participant ER; Tankus 2012); units and field potentials from one device 0. [concurrent] 5, all surface grids. Known-item recall 1.0 (published). Read in full: [[2]](#ref-2), [[3]](#ref-3).

**M06 intracranial-spike-field-feature-fusion** (new topic). Inclusion rule: setting above; design of interest: one decoder fed by more than one signal scale (spike counts with LFP, HLFP, spike band power or ECoG power), compared with each scale alone on the same trials; combining bands or electrodes within one scale is not fusion. Counts: slot-filled 7345 unique studies; keyword matches 618 unique studies. Prior: one scale per decoder 19 of 19 (field potential 15, spikes 4); fusion 0. Sentence-level keyword matches (spike term, field-potential term, combination word) over the intracranial candidates: 13 entries, all first public 2020 or later. Outside speech: Bansal et al. 2012 [[6]](#ref-6). [later]: [[4]](#ref-4), [[10]](#ref-10), [[5]](#ref-5). Recall sample: 30 matches over the whole collection, none a prior decoder of recorded speech activity with fused scales. Known-item recall 1.0 (7 seeds). Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[10]](#ref-10), [[5]](#ref-5).

**M12 neural-speech-channel-selection-validation** (published table, reused). Inclusion rule: published rule, counted at the target time, with Tankus et al. 2012 added (unit subset chosen on separate auditory-control trials). Counts: slot-filled 6960 unique studies; keyword matches 37 unique studies. Of 8 prior studies, 7 select from data: kept off scored trials 4 (Leuthardt et al. 2011 [[13]](#ref-13), separate screening run; Tankus et al. 2012; Yoshimura et al. 2016; Martin 2017), on scored trials and stated 2 (Suppes et al. 1997; Kellis et al. 2010), not stated 1; a priori subset 1. Intracranial only: 6 prior, kept off 3. Target: on scored trials, stated. Same group: Majima et al. 2014 [[14]](#ref-14) (non-speech ECoG) supplied the selection procedure. State of the art: [[9]](#ref-9) ([later]). Known-item recall 0.8 (published). Read in full: [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ibayashi, K., Kunii, N., Matsuo, T., Ishishita, Y., Shimada, S., Kawai, K., et al. “Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex.” *Frontiers in Neuroscience*, 2018, 12, 221. doi:[10.3389/fnins.2018.00221](https://doi.org/10.3389/fnins.2018.00221). Target. Published version (Original Research, 2018-04-05), PMC5895763. [wiki: pmc-5895763-hybridsig](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5895763-hybridsig/article.md) [wiki: pmc-5895763-hybridvsmc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5895763-hybridvsmc/article.md) [wiki: doi-10.3389-fnins.2018.00221](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2018.00221/article.md)
2. <a id="ref-2"></a>Tankus, A., Fried, I., Shoham, S. “Structured neuronal encoding and decoding of human speech features.” *Nature Communications*, 2012, 3, 1015. doi:[10.1038/ncomms1995](https://doi.org/10.1038/ncomms1995). Prior; deciding prior for M05, M06 and M12 (depth-electrode units, five uttered vowels; sparse decoder trained on the training set only). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/structured-neuronal-encoding-and-decoding-of-human-speech-features) [wiki: doi-10.1038-ncomms1995](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-ncomms1995/article.md)
3. <a id="ref-3"></a>Brumberg, J. S., Wright, E. J., Andreasen, D. S., Guenther, F. H., Kennedy, P. R. “Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex.” *Frontiers in Neuroscience*, 2011, 5, 65. doi:[10.3389/fnins.2011.00065](https://doi.org/10.3389/fnins.2011.00065). Prior; deciding prior for M05 and M06 (Neurotrophic electrode, unit spikes only). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i) [wiki: doi-10.3389-fnins.2011.00065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2011.00065/article.md) [wiki: pmc-3096823-phoneme-intracortical](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phoneme-intracortical/article.md) [wiki: pmc-3096823-phonintent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phonintent/article.md)
4. <a id="ref-4"></a>Stavisky, S. D., Willett, F. R., Wilson, G. H., Murphy, B. A., Rezaii, P., Avansino, D. T., et al. “Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis.” *eLife*, 2019, 8, e46015. doi:[10.7554/eLife.46015](https://doi.org/10.7554/eLife.46015). Classification of nine syllables plus silence from threshold crossings and HLFP (bioRxiv 2018-12). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-ensemble-dynamics-in-dorsal-motor-cortex-during-speech-in-people-with-paralysis) [wiki: pmc-6954053-t5t8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6954053-t5t8/article.md) [wiki: pmc-6954053-dorsalmcx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6954053-dorsalmcx/article.md)
5. <a id="ref-5"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). State of the art for M06: threshold crossings and spike band power, attempted speech (bioRxiv 2023-01). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md) [wiki: pmc-10468393-neuroprosthesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10468393-neuroprosthesis/article.md)
6. <a id="ref-6"></a>Bansal, A. K., Truccolo, W., Vargas-Irwin, C. E., Donoghue, J. P. “Decoding 3D reach and grasp from hybrid signals in motor and premotor cortices: spikes, multiunit activity, and local field potentials.” *Journal of Neurophysiology*, 2012, 107, 1337-1355. doi:[10.1152/jn.00781.2011](https://doi.org/10.1152/jn.00781.2011). Prior outside speech; cited in the target's Discussion (Bansal et al., 2012).
7. <a id="ref-7"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; deciding prior for M12 (SLR without advance dimension reduction, nested cross-validation). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
8. <a id="ref-8"></a>Martin, S. “Understanding and Decoding Imagined Speech using Electrocorticographic Recordings in Humans.” *École Polytechnique Fédérale de Lausanne, PhD thesis 7740*, 2017. doi:[10.5075/epfl-thesis-7740](https://doi.org/10.5075/epfl-thesis-7740). Prior; deciding prior for M12 (feature selection in an inner cross-validation loop). [wiki: doi-10.5075-epfl-thesis-7740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5075-epfl-thesis-7740/article.md)
9. <a id="ref-9"></a>Alba Diaz, P. A., Kwon, J., Berstis, K., Weed, M., Ferrari, P., Wang, J. “Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication.” *Frontiers in Human Neuroscience*, 2026, 20, 1925703. doi:[10.3389/fnhum.2026.1925703](https://doi.org/10.3389/fnhum.2026.1925703). State of the art for M12: MEG sensor selection on the training set only. [later] [wiki: pmc-13642280-megsensor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensor/article.md) [wiki: pmc-13642280-megopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megopt/article.md) [wiki: pmc-13642280-megsens](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsens/article.md) [wiki: pmc-13642280-megsensors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensors/article.md) [wiki: pmc-13642280-megsensorset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensorset/article.md) [wiki: pmc-13642280-megspk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megspk/article.md)
10. <a id="ref-10"></a>Wilson, G. H., Stavisky, S. D., Willett, F. R., Avansino, D. T., Kelemen, J. N., Hochberg, L. R., et al. “Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus.” *Journal of Neural Engineering*, 2020, 17(6), 066007. doi:[10.1088/1741-2552/abbfef](https://doi.org/10.1088/1741-2552/abbfef). HLFP versus threshold-crossing spikes for 39 phonemes. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-english-from-intracortical-electrode-arrays-in-dorsal-precentral-gyrus) [wiki: doi-10.1088-1741-2552-abbfef](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abbfef/article.md) [wiki: pmc-8293867-dorsal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8293867-dorsal/article.md)
11. <a id="ref-11"></a>Blakely, T., Miller, K. J., Rao, R. P. N., Holmes, M. D., Ojemann, J. G. “Localization and classification of phonemes using high spatial resolution electrocorticography (ECoG) grids.” *2008 30th Annual International Conference of the IEEE Engineering in Medicine and Biology Society*, 2008, 4964-4967. doi:[10.1109/IEMBS.2008.4650328](https://doi.org/10.1109/IEMBS.2008.4650328). Prior; in the target's reference list; counted in the M05 and M06 populations from the target's account.
12. <a id="ref-12"></a>Kellis, S., Miller, K., Thomson, K., Brown, R., House, P., Greger, B. “Decoding spoken words using local field potentials recorded from the cortical surface.” *Journal of Neural Engineering*, 2010, 7(5), 056007. doi:[10.1088/1741-2560/7/5/056007](https://doi.org/10.1088/1741-2560/7/5/056007). Prior; M05 and M12 counts (micro-ECoG; electrode ranking on scored data). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface) [wiki: doi-10.1088-1741-2560-7-5-056007](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-5-056007/article.md) [wiki: pmc-2970568-lfpwords](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2970568-lfpwords/article.md)
13. <a id="ref-13"></a>Leuthardt, E. C., Gaona, C., Sharma, M., Szrama, N., Roland, J., Freudenberg, Z., et al. “Using the electrocorticographic speech network to control a brain-computer interface in humans.” *Journal of Neural Engineering*, 2011, 8(3), 036004. doi:[10.1088/1741-2560/8/3/036004](https://doi.org/10.1088/1741-2560/8/3/036004). Prior; M12 count (channel screening on a separate run). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans) [wiki: doi-10.1088-1741-2560-8-3-036004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-3-036004/article.md)
14. <a id="ref-14"></a>Majima, K., Matsuo, T., Kawasaki, K., Kawai, K., Saito, N., Hasegawa, I., et al. “Decoding visual object categories from temporal correlations of ECoG signals.” *NeuroImage*, 2014, 90, 74-83. doi:[10.1016/j.neuroimage.2013.12.020](https://doi.org/10.1016/j.neuroimage.2013.12.020). Prior, same group, outside speech; source of the target's normalization and selection procedure.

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
- [`components/M05/intracranial-speech-electrode-scale.csv`](../../components/M05/intracranial-speech-electrode-scale.csv): M05 topic "intracranial-speech-electrode-scale", every candidate paper with its decision (7329 slot-filled, 618 pattern match, usual design in 2, 4 read in full)
- [`components/M06/intracranial-spike-field-feature-fusion.csv`](../../components/M06/intracranial-spike-field-feature-fusion.csv): M06 topic "intracranial-spike-field-feature-fusion", every candidate paper with its decision (7345 slot-filled, 618 pattern match, usual design in 19, 5 read in full)
- [`components/M12/neural-speech-channel-selection-validation.csv`](../../components/M12/neural-speech-channel-selection-validation.csv): M12 topic "neural-speech-channel-selection-validation", every candidate paper with its decision (6960 slot-filled, 37 pattern match, usual design in 5, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Decoding spoken phonemes from sensorimotor cortex with High-Density ECoG grids](../decoding-spoken-phonemes-from-sensorimotor-cortex-with-high-density-ecog-grids/) (2018). Spatiotemporal templates on HD-ECoG (M06, M05) reuse the group's gesture decoder; the density claim is untested: standard. Voice-onset and rest anchoring confound the temporal gain.
- [Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features](../inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features/) (2018). Covariance tangent-space + RVM (M06) is new to imagined-speech EEG but beats only at-chance baselines; evaluation is behind: no test against chance, which 3 of 7 priors ran.
- [Real-time classification of auditory sentences using evoked cortical activity in humans](../real-time-classification-of-auditory-sentences-using-evoked-cortical-activity/) (2018). First online sentence classifier from brain signals (M13), standard across signals; template and phone-scoring decoders (M06) standard; tests only re-identify ten training recordings.
- [Speech Recognition via fNIRS Based Brain Signals](../speech-recognition-via-fnirs-based-brain-signals/) (2018). Sensor, per-listener alignment and time-segment output are standard, the latter two following an earlier fMRI model; evaluation is behind: one hearing makes classes equal time.
- [A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method](../a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method/) (2019). Needs-oriented prompt text (M11) is behind: designed, phoneme-balanced patient corpora with recognition results predate it. The claimed SSR gain has no test set or numbers (M12).
- [Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity](../classification-of-articulator-movements-and-movement-direction-from-se/) (2019). HD-ECoG articulator and tongue-direction classes (M04) and patch sweep (M05) are standard; the ca. 1 cm² area picks and scores positions on the same trials (M12 behind).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

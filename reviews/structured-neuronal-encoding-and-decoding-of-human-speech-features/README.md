# Structured neuronal encoding and decoding of human speech features

Ariel Tankus, Itzhak Fried, Shy Shoham. Nature Communications 3:1015, 2012. [doi:10.1038/ncomms1995](https://doi.org/10.1038/ncomms1995)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Same overt task | No separate action |  | ● Standard (Usual practice.) |
| M02 Teacher signal | None | None |  | ● Standard (Usual practice.) |
| M03 Train / calibrate | One decoder, pooled units | Decoder per participant |  | ● Standard (Pooling judged under M12.) |
| M04 Use-time act | Overt vowels, blocked | Overt or attempted |  | ● Standard (Blocked by instruction.) |
| M05 Sensing | Depth microwires, STG, rAC/MOF | Surface grid, 3 of 5 | 3 of 5 | ● Standard (Pooled; shown once.) |
| M06 Decoding | L1-sparse linear, all units | Fitted decoder, 3 of 5 | 3 of 5 | ● Standard (No ablation.) |
| M07 Runtime aids | Closed 5-vowel set | No LM |  | ● Standard (Usual practice.) |
| M08 Output | Vowel label, offline | Class label |  | ● Standard (Offline.) |
| M09 Confirmation | None | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | None | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Instructed vowel | Prompted label |  | ● Standard (Error trials unstated.) |
| M12 Evaluation | Pooled 606 units, 6-fold CV | Per participant, 5 of 5 | 5 of 5 | ▼ Behind (No per-patient result.) |
| M13 Hardware & limits | Clinical depth electrodes | Clinical monitoring |  | ● Standard (Usual practice.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the sensor (M05: depth-microwire single units in STG and rostral anterior cingulate / medial orbitofrontal cortex) and uses a sparse linear decoder (M06); both are standard: the site has no precedent among the 5 prior intracranial speech decoders but is decoded once, pooled, and the decoder is in the fitted family 3 of the 5 used (Appendix). Its evaluation (M12) is behind: all 5 prior decoders scored each participant's simultaneously recorded activity (Appendix), whereas the 93% five-vowel accuracy pools 606 units over 11 patients, a population no patient carries. The strongest confound is a pre-beep baseline bin among the inputs in a blocked design (§ Methods), with no baseline-only control. The tongue-height structure claim rests on an ordering selected for band-diagonality with no null; the authors themselves cite Brumberg et al.'s tongue-height effect on per-phoneme accuracy (§ Discussion) [[2]](#ref-2). The tuning results stand; the BMI application the authors propose (Abstract: "could be applied") rests on overt vowels from patients who speak.

## Against the field, component by component

### M05 Sensors: recording site and electrode type

**Usual approach:** Before 2012-02, 3 of the 5 intracranial speech decoders read surface grids [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5) and 2 read sorted units from one Neurotrophic Electrode in left ventral precentral gyrus of one locked-in participant [[6]](#ref-6), [[2]](#ref-2) (Appendix).

**State of the art:** Khanna et al. (2024) [later] decode primary cardinal vowels of planned words from Neuropixels single neurons in left prefrontal cortex at ROC-AUC 0.79, using 272 neurons pooled across five participants (phoneme chance AUC 0.48) [[7]](#ref-7). Metric and task differ, so the two cannot be ranked [[7]](#ref-7).

Temporal sites were not new [[3]](#ref-3), [[8]](#ref-8); sorted medial-frontal and temporal units as input were (0 of 5 priors, Appendix). Only 49 of 606 analysed units (8%) were speech-related (§ Results), and the auditory exclusion kept 32 of 64 STG units (§ Methods). Standard: site and pooling are confounded (§ Methods).

### M06 Decoder: sparse linear classifier

**Usual approach:** A fitted decoder in 3 of 5 priors (Appendix): Kalman regression [[6]](#ref-6), classifiers over 38 phonemes [[2]](#ref-2), per-electrode classifiers [[5]](#ref-5). The paper's basis-pursuit-denoising map, trained on all units without selection (§ Methods), is in that family.

**State of the art:** Willett et al. (2023) [later] classify 39 isolated attempted phonemes at 62% with naive Bayes on 1 s of area-6v array activity in one participant [[9]](#ref-9) (chance about 2.6%)<!--calc-->. The target's 93% over five vowels (chance 20%) is not comparable (§ Results); Brumberg et al. reach 16–21% over 38 phonemes at the same 2.6% chance, from one electrode in a locked-in participant [[2]](#ref-2).

Sparsity is supported only by the authors' [concurrent] paper [[10]](#ref-10), cited for "superior decoding performance and speed relative to neuron-dropping decoders" (§ Methods); no unregularised or speech-unit-only decoder is run. Standard.

### M12 Evaluation: pooled population and error structure

**Usual approach:** Per-participant decoding of simultaneously recorded activity, 5 of 5 priors (Appendix); Pei et al. scored each of eight subjects separately, 40.7% for four overt-word vowels at the best single electrode (chance 25%) [[5]](#ref-5). The paper decodes 606 units from 14 sessions in 11 patients, second-session units counted as new, without stating how trials were aligned (§ Methods).

**State of the art:** Wandelt et al. (2024) [later] decode six words and two pseudowords spoken internally from supramarginal single neurons per participant, online, 79% and 23% in two participants (chance 12.5%) [[11]](#ref-11). Khanna et al. [later] still pool [[7]](#ref-7).

Behind: 3 of 5 priors have one participant (Guenther and Brumberg share one); best comparable: Pei et al. [[5]](#ref-5), the only prior scoring several participants separately. The P < 10^-5 comes from a one-sample t-test over n = 6 cross-validation runs, treating folds that share training data as independent (§ Results). The ordering was "selected" on a matrix computed after dropping 20% of units "to increase the amount of confusions" (§ Methods); five vowels on a cycle have 12 distinct orders, so a random match has probability about 8%<!--calc-->; the reported consistency across subpopulations (§ Results, Fig. 3b) reuses the same units, and no null is reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Same overt task | No separate action | – | standard |
| M02 Training-only supervision | None | None | – | standard |
| M03 Training and adaptation | One decoder, pooled units | Decoder per participant | – | standard |
| M04 Use-time action | Overt vowels, blocked | Overt or attempted | – | standard |
| M05 Sensors | Depth microwires, STG, rAC/MOF | Surface grid, 3 of 5 (3) | [[7]](#ref-7) (2024): AUC 0.79 | standard |
| M06 Processing and decoding | L1-sparse linear, all units | Fitted decoder, 3 of 5 (3) | [[9]](#ref-9) (2023): 62%, 39 phonemes | standard |
| M07 Lexicon and LM | Closed 5-vowel set | No LM | – | standard |
| M08 Output | Vowel label, offline | Class label | – | standard |
| M09 Confirmation | None | Offline | – | not applicable |
| M10 Correction | None | Offline | – | not applicable |
| M11 Reference construction | Instructed vowel | Prompted label | – | standard |
| M12 Evaluation | Pooled 606 units, 6-fold CV | Per participant, 5 of 5 (5) | [[11]](#ref-11) (2024): 79%, 23% | behind |
| M13 Device and cost | Clinical depth electrodes | Clinical monitoring | – | standard |

## Where the claims outrun the evidence

- Baseline bin in a blocked design: each syllable was repeated after one oral instruction and a pre-beep bin is an input (§ Methods), so block-wise drift is decodable.
- Production or hearing: responses are taken 0–200 ms after speech onset, while patients hear their own vowel, and the exclusion used another speaker (§ Methods). The authors concede "the inherent difficulty to distinguish between auditory- and speech-related neuronal activations" (§ Results), yet infer a motor-control role (§ Discussion).
- Weak tuning criterion: a three-parameter cosine on five vowel means at R2 > 0.7 (§ Methods) leaves two degrees of freedom<!--calc-->.

## What the field needs next

- M12: per-patient decoding on held-out sessions, with baseline-only and shuffled-block controls.
- M05: playback of the patient's own vowels, to separate production from hearing in STG.
- M06: the same folds with an unregularised decoder and with the 49 speech-related units.
- M12: a permutation null over orderings.

## Questions for the authors

- How were trials from different patients combined into population vectors, and how many entered each fold?
- What does each patient reach on his or her own units, and the baseline bin alone?
- Were blocks interleaved, and mispronounced trials excluded?

## Appendix: literature search

Setting (one boundary for all checked slots): human studies that decode produced, attempted or imagined speech from intracranial recordings, taken from the published intracranial test-partition ledger pattern (618 unique studies, all years, pattern match) and hand-screened to decoders; prior = first public before 2012-02, [concurrent] = 2012-02 to 2013-02. Prior decoder population: 5 unique studies (Guenther 2009 with its Interspeech report, Kellis 2010, Leuthardt 2011, Brumberg 2011, Pei 2011). Off-population: reviews, perception studies (Pasley 2012, Formisano 2008), mapping without a decoder. [concurrent]: Matthews 2012 thesis; Tankus et al. 2012 [[10]](#ref-10). Same-group earlier speech decoders: none in the ledger or the target's reference list. Known-item recall: the 4 target-cited intracranial speech decoders with ledger entries (refs. 22, 23, 26, 27) all fall in the pattern population (recall 1.0). Blakely et al. 2008 (EMBC; four phonemes, as described by Brumberg 2011) is a prior decoder outside the ledger and not cited by the target; it does not change the counts above.

- M05, intracranial-speech-recording-site. Inclusion rule: setting above; design of interest is the site and electrode type the decoder reads (surface grid, penetrating electrode in ventral precentral or premotor cortex, depth microwires with sorted units outside motor cortex); single units without a decoder are site precedents only [[8]](#ref-8). Ledger: 618 unique studies (pattern match). At the target's time: surface grid 3 of 5, ventral precentral penetrating electrode 2 of 5 (one participant), depth microwires outside motor cortex 0 of 5 (pattern match, methods checked). Whole-wiki full-text pattern (microwire, depth electrode, single unit or single neuron within 200 characters of a speech term; reference lists removed): 256 folder hits, 4 prior studies, none a decoder from depth microwires outside motor cortex (one is Brumberg 2011, precentral units). Read in full: [[3]](#ref-3), [[2]](#ref-2), [[7]](#ref-7). Known-item recall 1.0.
- M06, intracranial-speech-classifier-family. Inclusion rule: setting above; design of interest is the classifier family (fitted decoder, nearest centroid, online power threshold) and whether an L1 constraint replaces unit selection. Ledger: 618 unique studies (pattern match). At the target's time: fitted decoder 3 of 5, nearest centroid 1 of 5, power threshold 1 of 5. Read in full: [[6]](#ref-6), [[2]](#ref-2), [[9]](#ref-9). Known-item recall 1.0.
- M12, intracranial-speech-test-partition. Inclusion rule: setting above; design of interest is per-participant decoding of simultaneously recorded activity versus a population pooled across participants or sessions, and how test trials are held out. Ledger: 618 unique studies (pattern match). At the target's time: per-participant 5 of 5, pooled 0 of 5; [later] pooled pseudopopulation [[7]](#ref-7). Read in full: [[5]](#ref-5), [[2]](#ref-2), [[11]](#ref-11). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Tankus, A., Fried, I., Shoham, S. “Structured neuronal encoding and decoding of human speech features.” *Nature Communications*, 2012, 3, 1015. doi:[10.1038/ncomms1995](https://doi.org/10.1038/ncomms1995). Target. Version of record, published 21 August 2012. [wiki: doi-10.1038-ncomms1995](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-ncomms1995/article.md)
2. <a id="ref-2"></a>Brumberg, J. S., Wright, E. J., Andreasen, D. S., Guenther, F. H., Kennedy, P. R. “Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex.” *Frontiers in Neuroscience*, 2011, 5, 65. doi:[10.3389/fnins.2011.00065](https://doi.org/10.3389/fnins.2011.00065). Prior; deciding prior for M06 and M12; cited by the target (ref. 22). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i) [wiki: doi-10.3389-fnins.2011.00065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2011.00065/article.md) [wiki: pmc-3096823-phoneme-intracortical](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phoneme-intracortical/article.md) [wiki: pmc-3096823-phonintent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phonintent/article.md)
3. <a id="ref-3"></a>Kellis, S., Miller, K., Thomson, K., Brown, R., House, P., Greger, B. “Decoding spoken words using local field potentials recorded from the cortical surface.” *Journal of Neural Engineering*, 2010, 7(5), 056007. doi:[10.1088/1741-2560/7/5/056007](https://doi.org/10.1088/1741-2560/7/5/056007). Prior; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface) [wiki: doi-10.1088-1741-2560-7-5-056007](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-5-056007/article.md) [wiki: pmc-2970568-lfpwords](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2970568-lfpwords/article.md)
4. <a id="ref-4"></a>Leuthardt, E. C., Gaona, C., Sharma, M., Szrama, N., Roland, J., Freudenberg, Z., et al. “Using the electrocorticographic speech network to control a brain-computer interface in humans.” *Journal of Neural Engineering*, 2011, 8(3), 036004. doi:[10.1088/1741-2560/8/3/036004](https://doi.org/10.1088/1741-2560/8/3/036004). Prior; cited by the target (ref. 27). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans) [wiki: doi-10.1088-1741-2560-8-3-036004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-3-036004/article.md) [wiki: pmc-3701859-ecognetwork](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3701859-ecognetwork/article.md)
5. <a id="ref-5"></a>Pei, X., Barbour, D. L., Leuthardt, E. C., Schalk, G. “Decoding vowels and consonants in spoken and imagined words using electrocorticographic signals in humans.” *Journal of Neural Engineering*, 2011, 8(4), 046028. doi:[10.1088/1741-2560/8/4/046028](https://doi.org/10.1088/1741-2560/8/4/046028). Prior; deciding prior for M12 (best comparable work); cited by the target (ref. 26). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h) [wiki: doi-10.1088-1741-2560-8-4-046028](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-4-046028/article.md) [wiki: pmc-3772685-vowelcons](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3772685-vowelcons/article.md)
6. <a id="ref-6"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). Prior; cited by the target (ref. 23). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md)
7. <a id="ref-7"></a>Khanna, A. R., Muñoz, W., Kim, Y. J., Kfir, Y., Paulk, A. C., Jamali, M., et al. “Single-neuronal elements of speech production in humans.” *Nature*, 2024, 626(7999), 603-610. doi:[10.1038/s41586-023-06982-w](https://doi.org/10.1038/s41586-023-06982-w). Later; state of the art for M05. [later] [wiki: pmc-10866697-snspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10866697-snspeech/article.md)
8. <a id="ref-8"></a>Ojemann, G. A., Creutzfeldt, O., Lettich, E., Haglund, M. M. “Neuronal activity in human lateral temporal cortex related to short-term verbal memory, naming and reading.” *Brain*, 1988, 111(6), 1383-1403. doi:[10.1093/brain/111.6.1383](https://doi.org/10.1093/brain/111.6.1383). Prior; single-unit site precedent without a decoder, described through the target's citation (ref. 9).
9. <a id="ref-9"></a>Willett, F. R., Kunz, E. M., Fan, C., Avansino, D. T., Wilson, G. H., Choi, E. Y., et al. “A high-performance speech neuroprosthesis.” *Nature*, 2023, 620(7976), 1031-1036. doi:[10.1038/s41586-023-06377-x](https://doi.org/10.1038/s41586-023-06377-x). Later; state of the art for M06. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-speech-neuroprosthesis) [wiki: doi-10.1038-s41586-023-06377-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06377-x/article.md)
10. <a id="ref-10"></a>Tankus, A., Fried, I., Shoham, S. “Sparse decoding of multiple spike trains for brain-machine interfaces.” *Journal of Neural Engineering*, 2012, 9(5), 054001. doi:[10.1088/1741-2560/9/5/054001](https://doi.org/10.1088/1741-2560/9/5/054001). Concurrent; same group; cited by the target as in press (ref. 35). [concurrent]
11. <a id="ref-11"></a>Wandelt, S. K., Bjånes, D. A., Pejsa, K., Lee, B., Liu, C., Andersen, R. A. “Representation of internal speech by single neurons in human supramarginal gyrus.” *Nature Human Behaviour*, 2024, 8(6), 1136-1149. doi:[10.1038/s41562-024-01867-y](https://doi.org/10.1038/s41562-024-01867-y). Later; state of the art for M12. [later] [wiki: doi-10.1038-s41562-024-01867-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41562-024-01867-y/article.md) [wiki: pmc-11199147-internalsmg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11199147-internalsmg/article.md)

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


## More reviews in Other sensors

- [Multimodal Deep Learning](../multimodal-deep-learning/) (2011). Best visual-only AVLetters result when published (64.4% vs 58.85%), now well behind (81.85%); the lead comes from audio used only in training, with extra unlabeled data.
- [Conversion from Facial Myoelectric Signals to Speech: A Unit Selection Approach](../conversion-from-facial-myoelectric-signals-to-speech-a-unit-selection-approach/) (2014). Level with the group's earlier Gaussian mapping on two shared sessions (5.75/5.19 vs 5.92/5.6 dB), on 20 and 13 utterances that also set the unit settings; claimed naturalness gain unmeasured.
- [Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory](../articulatory-to-speech-conversion-using-bi-directional-long-short-term-memory/) (2018). No matched benchmark at the time: 30.1% listener WER from EMA alone on the full mngu0 split; predicting F0 and voicing from articulation predates it, and its superiority claims rest on other data.
- [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/) (2020). Below the best earlier EMG result (89-92% on 5-6 commands vs 95.5% on 10 digits with 3 channels, 2005); the skin patch repeats the group's 2019 design; one tester, no voice-loss patient.
- [Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis](../ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis/) (2020). Decoding, output standard: mel + pretrained WaveGlow is new to ultrasound but predates it from ECoG; 0.10 dB MCD gain, vocoder not isolated; evaluation behind: no intelligibility test.
- [Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor](../force-induced-ion-generation-in-zwitterionic-hydrogels-for-a-sensitive-silent-speech-sensor/) (2023). No matched prior: 95% on 26 Morse-coded letters is a two-pulse switch task, not speech, with its test cohort unstated; the hydrogel's fivefold sensitivity is never tested in recognition.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

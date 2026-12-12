# Decoding covert speech for intuitive control of brain-computer interfaces based on single-trial EEG: a feasibility study

Lea Tøttrup, Kasper Leerskov, Johannes Thorling Hadsund, Ernest Nlandu Kamavuako, Rasmus Leck Kæseler, Mads Jochumsen. 2019 IEEE 16th International Conference on Rehabilitation Robotics (ICORR), 689–693, 2019. [doi:10.1109/ICORR.2019.8779499](https://doi.org/10.1109/ICORR.2019.8779499)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Covert action, then the same action overtly 6 s later | Cued imagery trials |  | ● Standard (Overt repeat follows every covert trial.) |
| M02 Teacher signal | Class labels only | Class labels |  | ● Standard (No training-only signal.) |
| M03 Train / calibrate | Per-subject random forest, 7 healthy subjects | Per-subject classifiers |  | ● Standard (No patients.) |
| M04 Use-time act | 3 covert words, 2 arm motor imagery, idle; 6 classes | Speech classes only | 18 of 19 | ● Standard (Binary speech plus motor imagery in 2013.) |
| M05 Sensing | 25 wet EEG channels, 500 Hz; 3 EMG for onsets | Multichannel wet EEG |  | ● Standard (EMG not used to check covert silence.) |
| M06 Decoding | Slow means and band power to 80 Hz, random forest | Hand-crafted features, shallow classifier |  | ● Standard (Random forest on unspoken words since 2012.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed class set.) |
| M08 Output | One class label | Class label |  | ● Standard (No command execution.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No online use.) |
| M10 Correction | Offline | Offline |  | – Not applicable (No online use.) |
| M11 Eval reference | Covert onset copied from overt onset 6 s later | Cue-locked labels |  | ● Standard (Onset depends on the overt repeat.) |
| M12 Evaluation | Blocks of 4-8 repetitions, idle apart, random 10-fold over epochs | Classes interleaved | 4 of 7 | ▼ Behind (Blocked recording shown to inflate accuracy before.) |
| M13 Hardware & limits | Offline analysis | Offline |  | – Not applicable (No device.) |

</details>

## Verdict

The headline, 67 ± 9% for three covert words plus an idle class (four classes, seven participants) [[1]](#ref-1), has no shared measure: the closest earlier scalp-EEG word decoder, cited by the paper, reached 50.1% on three imagined short words without a rest class and 80.1% for a short versus a long word [[2]](#ref-2), and the recordings were not released, so no later study scores the same data. The one changed component, a single decoder over covert words, arm motor imagery and idle (M04), is standard: 1 of the 19 known earlier scalp-EEG covert-speech decoders (Appendix), Wang et al. (2013), had already merged motor and speech imagery in binary form [[3]](#ref-3), so the "first attempt" claim (§ I) does not hold. The evaluation (M12) is behind and undoes the main conclusion: each action was recorded in blocks of 4–8 repetitions, idle in separate 30 s periods, and epochs were split into random folds (§ II.C–D), the design for which Nguyen et al. measured 99.3% on blocked vowels against 49.0% in random order with the same pipeline [[2]](#ref-2), so above-chance covert-word accuracy is not shown to come from speech.

## Against the field, component by component

### M04 Use-time action: covert words, motor imagery and idle in one decoder

**Usual approach:** 18 of the 19 known earlier scalp-EEG covert-speech decoders score speech classes only (Appendix), such as five vowels and mute [[4]](#ref-4). The paper scores three covert words, two arm motor-imagery classes and idle together (six classes, § II.D): 61 ± 9% [[1]](#ref-1).

**State of the art:** Nguyen et al. (2019) [concurrent] decoded two hand motor-imagery and two imagined-word classes online with feedback at 52.5% in the final run (Table 1) [[5]](#ref-5); classes, channels and online condition differ, so no matched comparison exists.

The paper's claim reads "To the authors’ knowledge, this is the first attempt at combining covert speech and MI" (§ I). Wang et al. (2013) merged motor and speech imagery for the same purpose, with two-intention accuracies of 79.33% to 88.26% [[3]](#ref-3). Six classes mixing both would be a first at this scale (Appendix), but six-class chance is 16.7%<!--calc--> and the per-class rates of Fig. 7 (words 53–58%, motor imagery 53–62%, idle 84%) carry the recording confound of M12, so the larger class set does not show that the speech classes are decoded. The reading that "speech classes were as feasible as motor classes" (§ IV) sets three words plus idle (67%) against two motor-imagery classes plus idle (77%) (§ III.A–B), with chance levels of 25% and 33.3%<!--calc-->. Verdict: standard.

### M12 Evaluation: blocked recording scored by random folds

**Usual approach:** of the 7 earlier studies that state their class order, 4 interleave classes in random or pseudorandom order (Appendix): random trial order with random 10-fold splits [[2]](#ref-2), vowels and mute "randomly presented" [[4]](#ref-4), pseudo-random task permutations [[6]](#ref-6). Two recorded one word per block (Wester 2006; González-Castañeda et al. 2017, each word "repeated 33 times in succession"), and Porbadnigk et al. (2009) showed that this blocked accuracy falls to chance in random order, all three as reported by Nguyen et al. [[2]](#ref-2).

**State of the art:** Nguyen et al. (2018), cited by the paper, ran the matched control: one subject imagined each vowel in consecutive blocks, and the same pipeline with random cross-validation reached 99.3 ± 1.4%, against 49.0 ± 2.4% for randomly presented vowels (three classes, Discussion and Table 2); they conclude that "the high recognition rate is erroneously optimistic" [[2]](#ref-2).

With 4–8 consecutive repetitions per block and folds drawn over epochs, most test epochs have same-block, same-class neighbours in training<!--calc-->, so slow drift or fatigue can predict the label. Idle, the one class taken from separate rest periods (§ II.C), is the most accurate class in every scenario (§ III): 84 ± 9% against 57–62% for the words (Fig. 3). The authors concede that synchronized offline onsets inflate accuracy (§ IV), not the order effect. Verdict: behind; three read earlier studies interleave classes, Nguyen et al. the best of them, and the missing control undoes the conclusion that covert-speech accuracy "was above chance level" in a way usable for BCI control (§ V).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Covert action, then the same action overtly 6 s later | Cued imagery trials | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-subject random forest, 7 healthy subjects | Per-subject classifiers | – | standard |
| M04 Use-time action | 3 covert words, 2 arm motor imagery, idle; 6 classes | Speech classes only (18) | – | standard |
| M05 Sensors | 25 wet EEG channels, 500 Hz; 3 EMG for onsets | Multichannel wet EEG | – | standard |
| M06 Processing and decoding | Slow means and band power to 80 Hz, random forest | Hand-crafted features, shallow classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One class label | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Covert onset copied from overt onset 6 s later | Cue-locked labels | – | standard |
| M12 Evaluation | Blocks of 4-8 repetitions, idle apart, random 10-fold over epochs | Classes interleaved (4) | – | behind |
| M13 Device and cost | Offline analysis | Offline | – | not applicable |

## Where the claims outrun the evidence

- "Comparable to or better than previous studies" (§ IV) sets four classes including idle against the two-class 80.1% of Nguyen et al. [[2]](#ref-2) and an ECoG study; the authors' note of "methodological differences" (§ IV) is the whole comparison.
- Features include gamma (30–45 Hz) and high-gamma (55–80 Hz) power (§ II.D); the digastric EMG served only to time onsets (§ II.B), and no analysis in § III shows covert epochs free of muscle activity.
- Covert onsets are copied from overt onsets six seconds later (§ II.C); no condition without the overt repeat separates covert speech from planning it.

## What the field needs next

- M12: interleave word and motor-imagery classes in random order, take idle from the same runs, and hold out whole blocks or sessions.
- M04: score the six-class decoder online on new runs, as Nguyen et al. [concurrent] did for four classes [[5]](#ref-5), reporting information transfer rate for the 5 s epoch (§ IV).
- M05: use the recorded digastric EMG to screen covert epochs, and report accuracy without the gamma bands (§ II.D).

## Questions for the authors

- What are the covert-word accuracies when folds hold out whole blocks rather than epochs?
- What are the word-against-word accuracies with idle removed?

## Appendix: literature search

- **M04 / covert-speech-and-motor-imagery-combined-class-set** (also the population for M12). Inclusion rule: decoders that classify imagined, covert or inner speech units (vowels, syllables, words or commands) from scalp EEG, alone or with another signal, first public before 2018-12 (prior); 2018-12 to 2019-12 is [concurrent], later is [later]; versions of one study count once; intracranial, fNIRS-only and MEG-only decoders, reviews, analyses without a decoder, conceptual imagery without speech, biometric identification and motor-imagery-only systems are excluded; works the target cites are given a decision; known earlier decoders named by Nguyen et al. 2018 and 2019 count as having no source text. Collection counts: 5,595 unique studies with the slot filled; 481 unique studies from the record keyword pattern, 47 further records from main-text keyword matches; every candidate given an include or exclude decision. Population after merging versions by title: 19 prior, 7 with source text (Deng 2010, Torres-García 2012 [[7]](#ref-7), Min 2016 [[4]](#ref-4), Yoshimura 2016 [[6]](#ref-6), Wang 2017, Nguyen 2018 (published 2017-12) [[2]](#ref-2), Rezazadeh Sereshkeh 2017–2018 thesis) and 12 without (Wester 2006, Porbadnigk 2009, DaSalla 2009, D'Zmura 2009, Brigham and Kumar 2010, Chi 2011, Wang 2013 in Biomedical Signal Processing and Control, Wang, Zhang and Zhang 2013 [[3]](#ref-3), Salama 2014, Riaz 2015, Mohanchandra 2016, González-Castañeda 2017); Imani 2017 excluded as conceptual imagery; 7 [concurrent]. Design counts (confirmed, 19 prior): motor-imagery classes scored with speech classes 1 of 19 (Wang, Zhang and Zhang 2013, binary); more than two classes mixing both 0 of 19; combination proposed as future work 1 of 19. Usual design: speech classes only, 18 of 19. Known-item recall 1.0 (2 of 2). Read in full or at the matching passage: [[2]](#ref-2), [[5]](#ref-5), [[3]](#ref-3) (abstract).
- **M12 / imagined-speech-class-order-and-test-split**. Topic table extended for this review; its earlier population (7 unique studies from keyword matches) is unchanged. Inclusion rule: the 19 prior studies of the M04 topic; design compared: classes interleaved in random or pseudorandom order against one class per block, and the unit separating test from training epochs. Design counts (confirmed, 19 prior): interleaved 4 (Nguyen 2018, Min 2016, Yoshimura 2016, Rezazadeh Sereshkeh); one class per block 2 (Wester 2006, González-Castañeda 2017); blocked and random conditions compared 1 (Porbadnigk 2009); order not stated 12; later blocks held out 1. The three blocked or compared designs are known from Nguyen et al. 2018. [Concurrent]: Jahangiri and Sepulveda (2019, online 2018-12), one class per run [[8]](#ref-8). Read at the matching passage: [[2]](#ref-2), [[4]](#ref-4), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Tøttrup, L., Leerskov, K., Hadsund, J. T., Kamavuako, E. N., Kæseler, R. L., Jochumsen, M. “Decoding covert speech for intuitive control of brain-computer interfaces based on single-trial EEG: a feasibility study.” *2019 IEEE 16th International Conference on Rehabilitation Robotics (ICORR)*, 2019, 689–693. doi:[10.1109/ICORR.2019.8779499](https://doi.org/10.1109/ICORR.2019.8779499). Target; ICORR 2019, Toronto, June 2019; accepted author manuscript at Aalborg University [wiki: rs-31374711-coverteegltj](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-31374711-coverteegltj/article.md)
2. <a id="ref-2"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
3. <a id="ref-3"></a>Wang, L., Zhang, X., Zhang, Y. “Extending motor imagery by speech imagery for brain-computer interface.” *2013 35th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)*, 2013, 7056–7059. doi:[10.1109/EMBC.2013.6611183](https://doi.org/10.1109/EMBC.2013.6611183).
4. <a id="ref-4"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md)
5. <a id="ref-5"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI.” *PLOS ONE*, 2019, 14(3), e0212620. doi:[10.1371/journal.pone.0212620](https://doi.org/10.1371/journal.pone.0212620). [concurrent] [wiki: doi-10.1371-journal.pone.0212620](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0212620/article.md)
6. <a id="ref-6"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
7. <a id="ref-7"></a>Torres-García, A. A., Reyes-García, C. A., Villaseñor-Pineda, L. “Toward a Silent Speech Interface Based on Unspoken Speech.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2012)*, 2012, 370–373. doi:[10.5220/0003769603700373](https://doi.org/10.5220/0003769603700373). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/toward-a-silent-speech-interface-based-on-unspoken-speech) [wiki: doi-10.5220-0003769603700373](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003769603700373/article.md)
8. <a id="ref-8"></a>Jahangiri, A., Sepulveda, F. “The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data.” *Journal of Medical Systems*, 2019, 43, 20. doi:[10.1007/s10916-018-1137-9](https://doi.org/10.1007/s10916-018-1137-9). online 2018-12 [concurrent] [wiki: doi-10.1007-s10916-018-1137-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10916-018-1137-9/article.md) [wiki: pmc-6299054-highgammastage](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6299054-highgammastage/article.md)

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
- [`components/M04/covert-speech-and-motor-imagery-combined-class-set.csv`](../../components/M04/covert-speech-and-motor-imagery-combined-class-set.csv): M04 topic "covert-speech-and-motor-imagery-combined-class-set", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/imagined-speech-class-order-and-test-split.csv`](../../components/M12/imagined-speech-class-order-and-test-split.csv): M12 topic "imagined-speech-class-order-and-test-split", every candidate paper with its decision (6960 slot-filled, 7 pattern match, usual design in 4, 5 read in full)


## More reviews in Surface EMG

- [Can we decode phonetic features in inner speech using surface electromyography?](../can-we-decode-phonetic-features-in-inner-speech-using-surface-electromyography/) (2020). Still-face inner speech with overt and listening pairs is standard; its null rests on one model's prior-sensitive Bayes factors; one pooled forest is behind per-speaker sEMG evaluation.
- [Comparison of Classifiers for EMG based Speech Recognition](../comparison-of-classifiers-for-emg-based-speech-recognition/) (2020). Below the group's own 2017 audible result (93.25% vs 90.01%) and level silent on apparently the same Thai recordings; the eight-way classifier ranking rests on 2-point leads with no spread.
- [Digital Voicing of Silent Speech](../digital-voicing-of-silent-speech/) (2020). Silent-EMG target transfer extends a 2016 DTW recipe; the open corpus scored by WER became the shared test bed. Headline 94% gain is closed-vocabulary, 20 clips, one evaluator.
- [AlterEgo: A Personalized Wearable Silent Speech Interface](../alterego-a-personalized-wearable-silent-speech-interface/) (2018). Wearable headset that recognizes silently articulated words from face and jaw neuromuscular signals and answers through bone-conduction audio; abstract reports 92% median word accuracy in user studies.
- [Development of sEMG sensors and algorithms for silent speech recognition](../development-of-semg-sensors-and-algorithms-for-silent-speech-recognition/) (2018). Sensors, HMM decoder and class grammar are standard; the 8.9% WER is five of six subjects of the authors' uncited 2014 table (six-subject mean 11.2%).
- [Domain-Adversarial Training for Session Independent EMG-based Speech Recognition](../domain-adversarial-training-for-session-independent-emg-based-speech-recognition/) (2018). Best label-free result on unseen EMG-UKA sessions at matched training size in 2018 (28.5% WER held out); the gain comes from the neural frontend, adversarial training adds 4.7% relative.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

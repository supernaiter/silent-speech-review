# Automatic Detection of the Temporal Segmentation of Hand Movements in British English Cued Speech

Li Liu, Jianze Li, Gang Feng, Xiao-Ping Zhang. Interspeech 2019, pp. 2285-2289, September 2019. [DOI 10.21437/Interspeech.2019-2353](https://doi.org/10.21437/Interspeech.2019-2353)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | One hearing professional cuer, 97 British English sentences | One cuer, read sentences |  | ● Standard (907 monophthongs and 138 diphthongs; the authors plan multi-speaker data (Sec. 5).) |
| M02 Teacher signal | Hand-position labels from audio forced alignment, shifted by the lag model | Labels from audio alignment |  | ● Standard (Manual hand segments used to fit the lag constants.) |
| M03 Train / calibrate | Multi-Gaussian and two-layer LSTM trained from scratch on 80% of sentences | Trained on the cuer's own data |  | ● Standard (No pretraining.) |
| M04 Use-time act | Cueing while speaking aloud, British English | Cueing while speaking, French |  | ● Standard (Four hand positions and four slides for vowels.) |
| M05 Sensing | RGB video, 25 fps, no markers | RGB video |  | ● Standard (Hand centroid from background subtraction.) |
| M06 Decoding | Audio vowel segments shifted by a monophthong lag model, with a second lag model for the second part of each diphthong | Hand segments from audio or phoneme timing (of 7 classified French priors, 9 in all) | 3 of 9 | ▲ Ahead (No earlier hand-cue system (9, all French) times diphthong slides; gain over the monophthong model about 2 points, one cuer, two classifiers.) |
| M07 Runtime aids | None | None |  | – Not applicable (Four-class classification of given segments.) |
| M08 Output | Hand position per vowel segment (four classes) | Phoneme or syllable sequence |  | ● Standard (Component output, not text.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Audio forced alignment with manual check; manual hand segments as reference | Audio alignment |  | ● Standard (Lips assumed synchronous with audio.) |
| M12 Evaluation | 100 random 80/20 sentence splits; not stated whether lag constants are refitted per split | Held-out split with models fitted on training data |  | ✕ Not reported (Constants reported as fitted on the whole dataset; spread given as about 0.2%.) |
| M13 Hardware & limits | Offline, GPU training | Offline |  | ● Standard (No latency figures; test segmentation needs the transcript.) |

</details>

## Verdict

For one hearing British English cuer, the paper [[1]](#ref-1) reaches 60.68% (multi-Gaussian) and 65.38% (LSTM) accuracy on four hand positions, with no earlier figure for this language; the closest prior, the same group's French model, gave 61.91% on five positions [[2]](#ref-2), and later work on this corpus measures phoneme recognition instead, best at 16.23% phoneme error rate [[3]](#ref-3). The one changed component, an audio-driven lag model with a separate term for the second half of each diphthong slide, is ahead by design: none of the nine earlier hand-cue systems, all French, times diphthongs separately (Appendix), because French cueing has no diphthongs [[2]](#ref-2). Its own gain over the monophthong model is about 2 points (58.74% to 60.68%; 63.14% to 65.38%); most of the 13-point headline gain over audio timing comes from that earlier model <!--calc-->. The strongest overreach is the significance of that margin: the lag constants are reported as fitted on the whole dataset (Sec. 3) with no refitting per training split stated, so test sentences most likely shaped them, and the stated spread of about 0.2% is far below the sampling spread of a 20% test split <!--calc-->. Unsupported: a benefit for a full recogniser, since test segments come from forced alignment of the known transcript (Sec. 2.1, Algorithm 1), the group's 2018 recogniser found no significant gain from lag-based segmentation [[4]](#ref-4), and its [concurrent] French system gained 1.67 points with automatic hand positions [[5]](#ref-5); none tests the diphthong term.

## Against the field, component by component

### M06 Processing: timing the hand segments of diphthongs

**Usual approach:** of the seven earlier automatic cued speech systems whose hand timing is known, all French, three take hand segments straight from the phoneme timing [[6]](#ref-6); the others compensate the hand lead from hand kinematics [[7]](#ref-7), an isolated-vowel lag [[8]](#ref-8), a one-phoneme extension of training labels [[4]](#ref-4), or a monophthong lag model [[9]](#ref-9) (Appendix). The paper adds a further 0.1 s shift plus a sentence-final term for the second part of each diphthong (Eq. 4).

**State of the art:** the [concurrent] paper's hand-position figures on this corpus use annotated finger positions, not automatic tracking (65.03% with the monophthong model, 92.02% with true segments) [[5]](#ref-5); the best later recogniser here reaches 16.23% phoneme error rate (5-fold, 2025) [[3]](#ref-3); on five Mandarin cuers a learned lag model adds 0.3 points of vowel accuracy over a constant mean shift (96.06% vs 95.76%) [[10]](#ref-10) <!--calc-->.

The novelty holds as the authors scope it (Abstract; Appendix): the thesis behind the monophthong model notes that "French language does not have diphthongs" [[2]](#ref-2), and no other cued speech paper in the collection describes hand timing for diphthongs (Appendix). Kinematic segmentation [[7]](#ref-7) could find each half of a slide without a model, but was shown on French only. The gain is label-matched: both lag models share data, labels, features and splits (Sec. 4), so the 1.94 and 2.24-point gains isolate the diphthong term <!--calc-->. Repetition is across two classifiers and 100 random splits of one hearing interpreter's data; the 0.1 s offset between the halves (standard deviation 0.077 s over 138 diphthongs, Sec. 3.2) is untested on other cuers (deferred, Sec. 5). Verdict: ahead by design.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | One hearing professional cuer, 97 British English sentences | One cuer, read sentences | – | standard |
| M02 Training-only supervision | Hand-position labels from audio forced alignment, shifted by the lag model | Labels from audio alignment | – | standard |
| M03 Training and adaptation | Multi-Gaussian and two-layer LSTM trained from scratch on 80% of sentences | Trained on the cuer's own data | – | standard |
| M04 Use-time action | Cueing while speaking aloud, British English | Cueing while speaking, French | – | standard |
| M05 Sensors | RGB video, 25 fps, no markers | RGB video | – | standard |
| M06 Processing and decoding | Audio vowel segments shifted by a monophthong lag model, with a second lag model for the second part of each diphthong | Hand segments from audio or phoneme timing (of 7 classified French priors, 9 in all) (3) | – | ahead |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Hand position per vowel segment (four classes) | Phoneme or syllable sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Audio forced alignment with manual check; manual hand segments as reference | Audio alignment | – | standard |
| M12 Evaluation | 100 random 80/20 sentence splits; not stated whether lag constants are refitted per split | Held-out split with models fitted on training data | – | not reported |
| M13 Device and cost | Offline, GPU training | Offline | – | standard |

## Where the claims outrun the evidence

- Selection on test data: the mean lead (0.172 s), slope, diphthong offset and linear terms come from all vowels and all 138 diphthongs (Sec. 3.1-3.2), and the turning points are set by inspection (L-1 s; about L-0.8 s from Fig. 4); scoring then uses 80/20 splits of the same sentences (Sec. 4). The diphthong model adds four constants fitted on 138 items, so any overlap favours it more.
- The spread: if each vowel segment is scored once, about 210 test vowels per split give a binomial spread near 3 points <!--calc-->, so "std is about 0.2%" (Sec. 4) is most likely a standard error over overlapping splits; no paired test of the 2-point gain is given.
- Credit: of the "around 13%" gain over audio timing (Sec. 1), the earlier monophthong model gives 10.76 of 12.70 points (multi-Gaussian) and 12.37 of 14.61 (LSTM) <!--calc-->.
- Cross-language attributions: the larger lead spread than in French (0.150 s vs 0.077 s) is put down to diphthongs, though the authors note the different speakers (Sec. 3.1), and the ceiling gap (77.49% vs 62.26%) "probably" to four positions rather than five (Sec. 4); with one cuer per language, neither cause is separated.

## What the field needs next

- M06: fit the lag constants on training sentences only, report accuracy on second-half diphthong segments, and test on cuers not used for fitting.
- M06: give diphthong-aware hand targets to a recogniser that learns alignment on the same sentences [[3]](#ref-3), to see whether explicit timing still helps.
- M01: record deaf British English cuers to test whether the 0.1 s offset holds beyond one interpreter; a [later] study already calls these models "cuer-dependent piecewise linear" [[10]](#ref-10).

## Questions for the authors

- Were the constants of Eq. 2 and Eq. 4 refitted on each training split, or fitted once on all 97 sentences?
- Is "std is about 0.2%" the spread across the 100 splits or the standard error of their mean, and is the multi-Gaussian scored per frame or per segment?

## Appendix: literature search

**M06 / cued-speech-lip-hand-asynchrony** (topic table appended with this review's own population). Inclusion rule: automatic cued speech systems that classify or segment hand cues from recordings (hand position, vowel or syllable, alone or fused with lips), classified by how the hand segments are timed: from the audio or phoneme timing; hand lead compensated by a rule or a lag model; hand kinematics; learned alignment. Lip-only recognisers, cue synthesis, perception, neuroimaging and system definitions are excluded; versions count once; 2019-03 to 2020-03 is concurrent. Counts: slot-filled 7,345 unique studies; keyword matches 44 unique studies (main text); 165 candidates, each given an include or exclude decision. Prior systems: 9 unique (confirmed), 6 of them outside the collection; 7 classified; phoneme timing 3 [[6]](#ref-6) (two more by Heracleous et al., 2010 and 2012, characterised in [[5]](#ref-5)); one-phoneme rule 1 [[4]](#ref-4); monophthong lag model 1 [[9]](#ref-9), content read in [[2]](#ref-2); isolated-vowel lag 1 [[8]](#ref-8); hand kinematics 1 [[7]](#ref-7); unclassified 2 (Burger et al., 2005; Caplier et al., SPECOM 2004, French hand-gesture recognition cited by [[4]](#ref-4)). Diphthong-specific timing 0 of 9; French 9 of 9. Excluded lip-only priors include [[11]](#ref-11). Concurrent: 1 [[5]](#ref-5). Later: 13 unique, among them [[12]](#ref-12), [[10]](#ref-10), [[13]](#ref-13) and [[3]](#ref-3). Works cited by the target and decided: Attina et al. 2004 and 2005 (timing analysis and synthesis rules, excluded); lip-feature papers (excluded); the 2018 thesis (merged with its papers). Keyword check: "diphthong" in the main text of the 171 collection texts matching the cued speech keywords (the 165 candidates are unique studies after version merging and include items without source text), 14 hits, hand timing for diphthongs in the target alone. Known-item recall 1.0 (1 of 1). Read: [[4]](#ref-4), [[6]](#ref-6), [[2]](#ref-2) (Ch. 1 and 7), [[8]](#ref-8), [[10]](#ref-10), [[13]](#ref-13), [[3]](#ref-3) (Sec. 3-4), [[5]](#ref-5) (Table II, Sec. VI-C).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, L., Li, J., Feng, G., Zhang, X. “Automatic Detection of the Temporal Segmentation of Hand Movements in British English Cued Speech.” *Interspeech 2019*, 2019, 2285-2289. doi:[10.21437/Interspeech.2019-2353](https://doi.org/10.21437/Interspeech.2019-2353). [wiki: isca-liu19e_cshandseg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu19e_cshandseg/article.md)
2. <a id="ref-2"></a>Liu, L. “Modeling for Continuous Cued Speech Recognition in French using Advanced Machine Learning Methods.” *PhD thesis, Université Grenoble Alpes*, 2018. <https://theses.hal.science/tel-01960233>
3. <a id="ref-3"></a>Papadimitriou, K., Potamianos, G. “A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition.” *Interspeech 2025*, 2025, 4543-4547. doi:[10.21437/Interspeech.2025-2195](https://doi.org/10.21437/Interspeech.2025-2195). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition) [wiki: isca-papadimitriou25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-papadimitriou25_interspeech/article.md)
4. <a id="ref-4"></a>Liu, L., Hueber, T., Feng, G., Beautemps, D. “Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach.” *Interspeech 2018*, 2018, 2643-2647. doi:[10.21437/Interspeech.2018-2434](https://doi.org/10.21437/Interspeech.2018-2434). [wiki: isca-liu18h_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h_cuedspeech/article.md) [wiki: isca-liu18h-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h-cuedspeech/article.md)
5. <a id="ref-5"></a>Liu, L., Feng, G., Beautemps, D., Zhang, X. “Re-synchronization Using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition.” *IEEE Transactions on Multimedia*, 2021, 23, 292-305. doi:[10.1109/TMM.2020.2976493](https://doi.org/10.1109/TMM.2020.2976493). arXiv:[2001.00854](https://arxiv.org/abs/2001.00854). First version: EUSIPCO 2019, doi:10.23919/EUSIPCO.2019.8903053. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/re-synchronization-using-the-hand-preceding-model-for-multi-modal-fusion-in-automatic-continuous-cue) [wiki: arxiv-2001.00854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00854/article.md)
6. <a id="ref-6"></a>Heracleous, P., Beautemps, D., Aboutabit, N. “Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects.” *Interspeech 2009*, 2009, 1383-1386. doi:[10.21437/Interspeech.2009-427](https://doi.org/10.21437/Interspeech.2009-427). [wiki: isca-heracleous09_cuedrecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_cuedrecog/article.md) [wiki: isca-heracleous09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_interspeech/article.md)
7. <a id="ref-7"></a>Aboutabit, N., Beautemps, D., Besacier, L. “Hand and Lip Desynchronization Analysis in French Cued Speech: Automatic Temporal Segmentation of Hand Flow.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2006)*, 2006, I-633-I-636. doi:[10.1109/ICASSP.2006.1660100](https://doi.org/10.1109/ICASSP.2006.1660100).
8. <a id="ref-8"></a>Aboutabit, N., Beautemps, D., Besacier, L. “Automatic Identification of Vowels in the Cued Speech Context.” *6th International Conference on Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://hal.science/hal-00266694>
9. <a id="ref-9"></a>Liu, L., Feng, G., Beautemps, D. “Automatic Temporal Segmentation of Hand Movements for Hand Positions Recognition in French Cued Speech.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018, 3061-3065. doi:[10.1109/ICASSP.2018.8462090](https://doi.org/10.1109/ICASSP.2018.8462090).
10. <a id="ref-10"></a>Gao, L., Huang, S., Liu, L. “A Novel Interpretable and Generalizable Re-synchronization Model for Cued Speech based on a Multi-Cuer Corpus.” *Interspeech 2023*, 2023, 3407-3411. doi:[10.21437/Interspeech.2023-663](https://doi.org/10.21437/Interspeech.2023-663). arXiv:[2306.02596](https://arxiv.org/abs/2306.02596). [later] [wiki: arxiv-2306.02596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.02596/article.md) [wiki: isca-gao23c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gao23c_interspeech/article.md)
11. <a id="ref-11"></a>Aboutabit, N., Beautemps, D., Besacier, L. “Characterization of Cued Speech Vowels from the Inner Lip Contour.” *Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-309](https://doi.org/10.21437/Interspeech.2006-309). [wiki: isca-aboutabit06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit06_interspeech/article.md)
12. <a id="ref-12"></a>Sankar, S., Beautemps, D., Hueber, T. “Multistream Neural Architectures for Cued Speech Recognition Using a Pre-trained Visual Feature Extractor and Constrained CTC Decoding.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2022)*, 2022, 8477-8481. doi:[10.1109/ICASSP43922.2022.9746976](https://doi.org/10.1109/ICASSP43922.2022.9746976). arXiv:[2204.04965](https://arxiv.org/abs/2204.04965). [later] [wiki: arxiv-2204.04965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.04965/article.md)
13. <a id="ref-13"></a>Liu, L., Liu, L., Li, H. “Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 1559-1572. doi:[10.1109/TASLP.2024.3363446](https://doi.org/10.1109/TASLP.2024.3363446). arXiv:[2401.17604](https://arxiv.org/abs/2401.17604). [later] [wiki: arxiv-2401.17604](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.17604/article.md)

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
- [`components/M06/cued-speech-lip-hand-asynchrony.csv`](../../components/M06/cued-speech-lip-hand-asynchrony.csv): M06 topic "cued-speech-lip-hand-asynchrony", every candidate paper with its decision (7345 slot-filled, 44 pattern match, usual design in 4, 7 read in full)


## More reviews in Lip & face video

- [A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading](../a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading/) (2019). Explicit tone stage is new in Mandarin lip reading but standard: no repeated runs, and its 1.59-point CER margin bundles tone with video attention; tone without video is worse (42.23%).
- [Alternative Visual Units for an Optimized Phoneme-Based Lipreading System](../alternative-visual-units-for-an-optimized-phoneme-based-lipreading-system/) (2019). Level with the best only by repeating the authors' 2016 result (0.09-0.10 word correctness, 12 RMAV speakers); its larger phoneme-network gain mixes phoneme and word scores.
- [Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory](../automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho/) (2019). No shared measure: 88.2% on a private six-speaker digit set split at random by clip. Attention over frames had a 2016 precedent, and its 3.3-point lead rests on one run.
- [Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition](../investigating-the-lombard-effect-influence-on-end-to-end-audio-visual-speech-recognition/) (2019). First speaker-independent lip-reading results on Lombard speech (25.0% vs 27.8% word error with Lombard training); it misstates the sign of the plain-trained Lombard result.
- [Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading](../learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading/) (2019). Deep 3D and flow each had priors, only their pairing was new; Kinetics pre-training is new and carries the gain, unrepeated; the margin over the published 83.0% is 1.07.
- [Lip Reading Using Committee Networks With Two Different Types of Concatenated Frame Images](../lip-reading-using-committee-networks-with-two-different-types-of-concatenated-frame-blocks/) (2019). Not above the best earlier result: 90.9% on the OuluVS2 phrases against 91.8% for an uncited 2017 model; its landmark-patch gain rests on choices tuned on reported test accuracies.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

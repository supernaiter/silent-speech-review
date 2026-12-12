# Visual recognition of continuous Cued Speech using a tandem CNN-HMM approach

Liu, Hueber, Feng, Beautemps. Interspeech 2018, pp. 2643-2647. [doi:10.21437/Interspeech.2018-2434](https://doi.org/10.21437/Interspeech.2018-2434)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 238 connected sentences, recorded twice, released | Isolated tokens or words | 7 of 9 | ▲ Ahead (No earlier recogniser decoded connected sentences; one hearing cuer.) |
| M02 Teacher signal | Audio phoneme boundaries, hand boundaries extended one phoneme back | Audio-derived phonetic segmentation |  | ● Standard (Authors' learned hand segmentation gave no significant gain (Sec. 2.1.3).) |
| M03 Train / calibrate | Supervised CNNs; HMM-GMM training | HMM training |  | ● Standard (CNN training with early stopping and dropout; HMMs trained on the extracted features.) |
| M04 Use-time act | One hearing professional cuer | One or two cuers |  | ● Standard (No deaf cuer, unlike the 2012 decoder.) |
| M05 Sensing | RGB video, 50 fps, 720 x 576 | Video of a marked cuer |  | ● Standard (Same sensor class; the change is in processing.) |
| M06 Decoding | Unmarked lip and hand crops, CNN features, 3-stream triphone HMM | Contour or marker parameters from marked video | 9 of 9 | ▲ Ahead (First joint lip-and-hand decoding from unmarked video; tandem from lip reading.) |
| M07 Runtime aids | No lexicon or language model | No lexicon or language model |  | ● Standard (Insertions keep accuracy about 10 points below correctness.) |
| M08 Output | Phoneme sequence | Phoneme or word labels |  | ● Standard (34 phonetic classes.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Automatic transcription, manually post-checked | Corpus transcriptions |  | ● Standard (A later correction changed scores by 6 points.) |
| M12 Evaluation | 10 sentence-disjoint partitions; spread not given | Not counted |  | ✕ Not reported (Fusion gaps lie inside the interval for a difference; no per-partition spread.) |
| M13 Hardware & limits | Not reported | Not reported |  | ✕ Not reported (No runtime or hardware cost.) |

</details>

## Verdict

When it appeared, this was the first joint lip-and-hand phoneme decoder for connected cued speech sentences from unmarked video, at 73.3% correctness and 61.5% accuracy without lexicon or language model [[1]](#ref-1); the nearest earlier continuous decoder reached 82.9% correctness on 50 marker-tracked words and short phrases [[2]](#ref-2), and no later system has been rerun under its protocol: EcoCued reports 24.8% CER on a 35-phoneme relabelling of the same corpus with one split [[3]](#ref-3), and on the larger CSF22 corpus phoneme error is down to 22.5% [[4]](#ref-4)<!--calc--> and 8.35% [[5]](#ref-5), all [later]. The visual front end (M06) is ahead as a first demonstration: lip and hand crops encoded by small CNNs replace the marked video of all 9 earlier recognisers (Appendix), though the CNN-HMM tandem comes from the co-author's lip-reading system [[6]](#ref-6). The training material (M01) is ahead by design: none of the 9 decoded connected sentences (Appendix), and the released corpus became a French benchmark. The strongest overreach is Sec. 3.3, which sets 73.3% against 74.0% from a differently described task and leaves out the 82.9% of the paper's own seventh reference. The claim that middle fusion beats early fusion rests on gaps of 3.1 accuracy and 5.0 correctness points, both inside the interval of about 5.7 points for the difference of two estimates at about 4% each (Table 2)<!--calc-->.

## Against the field, component by component

### M06 Processing: unmarked lip and hand crops with CNN features

**Usual approach:** All 9 earlier recognisers (Appendix) worked from marked video: lip contours from lips painted blue [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), and hand features from colour marks or blue-colour tracking [[10]](#ref-10), [[2]](#ref-2), [[11]](#ref-11). The paper feeds 64 x 64 lip and hand crops to two-layer CNNs, adds the hand-crop centre as a position cue, and decodes with triphone HMMs (Sec. 2.1-2.2).

**State of the art:** No later result uses the target's protocol (ten sentence-disjoint partitions, 34 classes). EcoCued (2024) [later] reports 24.8% CER with 35 phonemes, one 4:1 split and 30 fps video, and places its re-implementation of this system at 38.0 [[3]](#ref-3). Later systems still read crops [[12]](#ref-12) or landmarks [[4]](#ref-4).

The CNN carries the result: on the same crops it lifts accuracy from 36.5% (PCA) to 61.5% (Table 2), partly through supervision, since PCA uses no labels (Sec. 2.1.3). CNN against PCA under an HMM-GMM decoder with early and middle fusion is the design of [[6]](#ref-6); the transfer to unmarked hand cues is new. Multistream fusion is not new either: [[10]](#ref-10) reached 95.2% on 50 isolated words with it (Table 1). The 9.6-point gap to the 82.9% marker-based decoder<!--calc--> is not the cost of dropping marks: it decoded 31 monophones over 50 repeated items [[2]](#ref-2). Hand position is the weak point: a [later] study by the same first author reaches 76.63% correctness (from 72.04%) only with ground-truth hand positions [[13]](#ref-13). Verdict: ahead by first demonstration of joint lip-and-hand phoneme decoding from unmarked video; the closest priors [[10]](#ref-10), [[2]](#ref-2) need marks.

### M01 Training material: connected sentences

**Usual approach:** Earlier recognisers used vowels, consonants or CV syllables at known instants [[8]](#ref-8), [[14]](#ref-14), isolated words [[10]](#ref-10), or continuous decoding of 50 words and short phrases [[2]](#ref-2), [[15]](#ref-15); 0 of 9 used connected sentences (Appendix). The paper records 238 sentences twice from one hearing professional cuer and releases them (Sec. 3.1).

**State of the art:** EcoCued (2024), 24.8% CER on a 35-phoneme relabelling, one 4:1 split [[3]](#ref-3); 79% accuracy with an audio teacher (74.2% frame-level) on one 80/10/10 split with unstated handling of repeated sentences (2021) [[16]](#ref-16), both [later]; shuffled splits inflate accuracy on this corpus by more than 8 points [[17]](#ref-17).

The authors' novelty statement (Sec. 1) holds for all 9 priors (Appendix). The limit is the single hearing cuer: the 2012 decoder had already tested a deaf cuer, at 81.5% [[2]](#ref-2), and the authors list more speakers as future work (Sec. 4). Verdict: ahead by design (0 of 9, Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 238 connected sentences, recorded twice, released | Isolated tokens or words (7) | 24.8% CER, 35-phoneme relabelling, one 4:1 split [[3]](#ref-3) | ahead |
| M02 Training-only supervision | Audio phoneme boundaries, hand boundaries extended one phoneme back | Audio-derived phonetic segmentation | – | standard |
| M03 Training and adaptation | Supervised CNNs; HMM-GMM training | HMM training | – | standard |
| M04 Use-time action | One hearing professional cuer | One or two cuers | – | standard |
| M05 Sensors | RGB video, 50 fps, 720 x 576 | Video of a marked cuer | – | standard |
| M06 Processing and decoding | Unmarked lip and hand crops, CNN features, 3-stream triphone HMM | Contour or marker parameters from marked video (9) | 24.8% CER, 35-phoneme relabelling, one 4:1 split [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | No lexicon or language model | No lexicon or language model | – | standard |
| M08 Output | Phoneme sequence | Phoneme or word labels | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Automatic transcription, manually post-checked | Corpus transcriptions | – | standard |
| M12 Evaluation | 10 sentence-disjoint partitions; spread not given | Not counted | – | not reported |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- **Comparison with earlier work (Sec. 3.3).** The 73.3% is called comparable to the 74.0% of [[18]](#ref-18), described there as isolated-word data, while Sec. 1 describes the same work as isolated phonemes with boundaries known at test. The 82.9% continuous result [[2]](#ref-2), cited in Sec. 1, is not compared, and correctness ignores the insertions that put accuracy about 10% lower (Sec. 3.3). The authors concede the corpora differ.
- **Middle over early fusion (Sec. 3.3).** S3CNN beats S2CNN by 3.1 accuracy points (58.4 to 61.5) and 5.0 correctness points (Table 2)<!--calc-->, within the interval of about 5.7 points for a difference. No spread over the 10 partitions is given; for a later 3-stream system on this corpus the partitions ranged from 68.52% to 72.33% [[17]](#ref-17)<!--calc-->.
- **Labels.** A [later] transcription fix raised one system by 6 points [[17]](#ref-17).

## What the field needs next

- M12: per-partition scores and paired tests for architecture comparisons on this corpus.
- M01: connected sentences from several cuers, deaf cuers included, with held-out-cuer tests.
- M06: hand-cue CNNs trained on audio boundaries, the extended ones of Sec. 2.1.3 and learned alignments.

## Questions for the authors

- Are the Table 2 values means over the 10 partitions, and what is their spread?
- Which condition of the 74.0% comparison applies: isolated phonemes with known boundaries, or isolated words?

## Appendix: literature search

**Population (both topics).** Automatic cued speech decoders (lips, hand cues or both, from video to phonemes, syllables or words) first public before 2018-03, from the 165 candidates of the topic table (keyword matches in 44 unique studies, main text, plus 103 further entries naming cued speech), each with an include or exclude decision, and the target's reference list. Included: 9 unique prior systems, 6 of them decoding hand and lips together. Read: [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[2]](#ref-2). Counted without source text, designs assigned from the target's Sec. 1, Sec. 2.1 of [[2]](#ref-2) and the abstracts: [[11]](#ref-11), [[14]](#ref-14), [[18]](#ref-18), [[15]](#ref-15); a 2010 IEICE Electronics Express letter reporting the 82.9% and 81.5% experiment is merged with [[2]](#ref-2). Static hand-gesture classifiers (Burger et al. 2005, colour glove; Caplier et al. 2004) are outside the decoder population. Concurrent: Liu et al., ICASSP 2018 (hand position recognition). Known-item recall 1.0 (1 of 1 cited recogniser present).

**M06 / cued-speech-visual-input-region.** Inclusion rule: systems classified by the visual region their streams read (lip contours or marker parameters; lip and/or hand crops; landmark coordinates; the whole upper-body frame), population as above. Counts: slot-filled 7,345 unique studies; keyword matches 44 unique studies (main text). Usual design at the target's date (confirmed for 5, assigned for 4): contour or marker parameters from marked video 9 of 9; crops from unmarked video 0 of 9. Later systems in the topic table [[4]](#ref-4), [[12]](#ref-12) are not counted. Read: the 5 above and [[3]](#ref-3). Known-item recall 1.0.

**M01 / cued-speech-recognition-material.** Inclusion rule: systems classified by material and decoded unit (isolated vowels, consonants or CV syllables at known instants; isolated words; continuous decoding of isolated words or short phrases; continuous decoding of connected sentences; sentences used only to extract tokens at known instants count as isolated tokens), population as above. Counts: slot-filled 3,882 unique studies; keyword matches 44 unique studies (main text). Usual design at the target's date (confirmed for 5, assigned for 4): isolated tokens or words 7 of 9; continuous decoding of words and short phrases 2; connected sentences 0. Read: the 5 above and [[3]](#ref-3). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, L., Hueber, T., Feng, G., Beautemps, D. “Visual recognition of continuous Cued Speech using a tandem CNN-HMM approach.” *Interspeech 2018*, 2018, 2643-2647. doi:[10.21437/Interspeech.2018-2434](https://doi.org/10.21437/Interspeech.2018-2434). [wiki: isca-liu18h-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h-cuedspeech/article.md) [wiki: isca-liu18h_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h_cuedspeech/article.md)
2. <a id="ref-2"></a>Heracleous, P., Beautemps, D., Hagita, N. “Continuous Phoneme Recognition in Cued Speech for French.” *20th European Signal Processing Conference (EUSIPCO 2012)*, 2012, 2090-2093. <https://new.eurasip.org/Proceedings/Eusipco/Eusipco2012/Conference/papers/1569574337.pdf>
3. <a id="ref-3"></a>Liu, L., Liu, L., Li, H. “Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 1559-1572. doi:[10.1109/TASLP.2024.3363446](https://doi.org/10.1109/TASLP.2024.3363446). arXiv:[2401.17604](https://arxiv.org/abs/2401.17604). [later] [wiki: arxiv-2401.17604](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.17604/article.md)
4. <a id="ref-4"></a>Sankar, S., Beautemps, D., Elisei, F., Perrotin, O., Hueber, T. “Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding.” *Interspeech 2023*, 2023, 4978-4982. doi:[10.21437/Interspeech.2023-1669](https://doi.org/10.21437/Interspeech.2023-1669). arXiv:[2306.08290](https://arxiv.org/abs/2306.08290). [later] [wiki: arxiv-2306.08290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.08290/article.md) [wiki: isca-sankar23-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sankar23-cuedspeech/article.md) [wiki: isca-sankar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sankar23_interspeech/article.md)
5. <a id="ref-5"></a>Papadimitriou, K., Potamianos, G. “A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition.” *Interspeech 2025*, 2025, 4543-4547. doi:[10.21437/Interspeech.2025-2195](https://doi.org/10.21437/Interspeech.2025-2195). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition) [wiki: isca-papadimitriou25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-papadimitriou25_interspeech/article.md)
6. <a id="ref-6"></a>Tatulli, E., Hueber, T. “Feature extraction using multimodal convolutional neural networks for visual speech recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2017)*, 2017, 2971-2975. doi:[10.1109/ICASSP.2017.7952701](https://doi.org/10.1109/ICASSP.2017.7952701). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition) [wiki: icassp2017-tatulli-multimodal-cnn-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2017-tatulli-multimodal-cnn-vsr/article.md)
7. <a id="ref-7"></a>Aboutabit, N., Beautemps, D., Besacier, L. “Characterization of Cued Speech Vowels from the Inner Lip Contour.” *Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-309](https://doi.org/10.21437/Interspeech.2006-309). [wiki: isca-aboutabit06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit06_interspeech/article.md)
8. <a id="ref-8"></a>Aboutabit, N., Beautemps, D., Clarke, J., Besacier, L. “A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case.” *Interspeech 2007*, 2007, 646-649. doi:[10.21437/Interspeech.2007-280](https://doi.org/10.21437/Interspeech.2007-280). [wiki: isca-aboutabit07-cued](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit07-cued/article.md) [wiki: isca-aboutabit07_cuedcv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit07_cuedcv/article.md) [wiki: isca-aboutabit07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit07_interspeech/article.md)
9. <a id="ref-9"></a>Aboutabit, N., Beautemps, D., Mathieu, O., Besacier, L. “Feature adaptation of hearing-impaired lip shapes: the vowel case in the Cued Speech context.” *Interspeech 2008*, 2008, 2843-2846. doi:[10.21437/Interspeech.2008-694](https://doi.org/10.21437/Interspeech.2008-694). [wiki: isca-aboutabit08_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit08_cuedspeech/article.md) [wiki: isca-aboutabit08_cuedvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit08_cuedvowel/article.md)
10. <a id="ref-10"></a>Heracleous, P., Beautemps, D., Aboutabit, N. “Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects.” *Interspeech 2009*, 2009, 1383-1386. doi:[10.21437/Interspeech.2009-427](https://doi.org/10.21437/Interspeech.2009-427). [wiki: isca-heracleous09_cuedrecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_cuedrecog/article.md) [wiki: isca-heracleous09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_interspeech/article.md)
11. <a id="ref-11"></a>Heracleous, P., Aboutabit, N., Beautemps, D. “Lip Shape and Hand Position Fusion for Automatic Vowel Recognition in Cued Speech for French.” *IEEE Signal Processing Letters*, 2009, 16, 339-342. doi:[10.1109/LSP.2009.2016011](https://doi.org/10.1109/LSP.2009.2016011).
12. <a id="ref-12"></a>Zhang, Y., Liu, L., Liu, L. “Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation.” *Proceedings of the 31st ACM International Conference on Multimedia (MM '23)*, 2023, 8781-8789. doi:[10.1145/3581783.3612134](https://doi.org/10.1145/3581783.3612134). arXiv:[2308.03432](https://arxiv.org/abs/2308.03432). [later] [wiki: arxiv-2308.03432](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.03432/article.md)
13. <a id="ref-13"></a>Liu, L., Feng, G., Beautemps, D., Zhang, X. “Re-synchronization using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition.” *IEEE Transactions on Multimedia*, 2021, 23, 292-305. doi:[10.1109/TMM.2020.2976493](https://doi.org/10.1109/TMM.2020.2976493). arXiv:[2001.00854](https://arxiv.org/abs/2001.00854). [later] [wiki: arxiv-2001.00854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00854/article.md)
14. <a id="ref-14"></a>Heracleous, P., Aboutabit, N., Beautemps, D. “HMM-based vowel and consonant automatic recognition in Cued Speech for French.” *IEEE International Conference on Virtual Environments, Human-Computer Interfaces and Measurements Systems (VECIMS 2009)*, 2009, 33-37. doi:[10.1109/VECIMS.2009.5068861](https://doi.org/10.1109/VECIMS.2009.5068861).
15. <a id="ref-15"></a>Heracleous, P., Hagita, N., Beautemps, D. “Gestures and Lip Shape Integration for Cued Speech Recognition.” *20th International Conference on Pattern Recognition (ICPR 2010)*, 2010, 2238-2241. doi:[10.1109/ICPR.2010.548](https://doi.org/10.1109/ICPR.2010.548).
16. <a id="ref-16"></a>Wang, J., Tang, Z., Li, X., Yu, M., Fang, Q., Liu, L. “Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition.” *Interspeech 2021*, 2021, 2986-2990. doi:[10.21437/Interspeech.2021-432](https://doi.org/10.21437/Interspeech.2021-432). arXiv:[2106.13686](https://arxiv.org/abs/2106.13686). [later] [wiki: arxiv-2106.13686-cmkdcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.13686-cmkdcs/article.md)
17. <a id="ref-17"></a>Sankar, S., Beautemps, D., Hueber, T. “Multistream Neural Architectures for Cued Speech Recognition Using a Pre-trained Visual Feature Extractor and Constrained CTC Decoding.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2022)*, 2022, 8477-8481. doi:[10.1109/ICASSP43922.2022.9746976](https://doi.org/10.1109/ICASSP43922.2022.9746976). arXiv:[2204.04965](https://arxiv.org/abs/2204.04965). [later] [wiki: arxiv-2204.04965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.04965/article.md)
18. <a id="ref-18"></a>Heracleous, P., Beautemps, D., Aboutabit, N. “Cued Speech automatic recognition in normal-hearing and deaf subjects.” *Speech Communication*, 2010, 52, 504-512. doi:[10.1016/j.specom.2010.03.001](https://doi.org/10.1016/j.specom.2010.03.001).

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
- [`components/M01/cued-speech-recognition-material.csv`](../../components/M01/cued-speech-recognition-material.csv): M01 topic "cued-speech-recognition-material", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/cued-speech-visual-input-region.csv`](../../components/M06/cued-speech-visual-input-region.csv): M06 topic "cued-speech-visual-input-region", every candidate paper with its decision (7345 slot-filled, 44 pattern match, usual design in 15, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex](../decoding-speech-with-integrated-hybrid-signals-recorded-from-the-human/) (2018). Hybrid unit/LFP/ECoG array and fused decoder are new among intracranial speech decoders but standard: whole-data selection (evaluation, behind); paired tests show no gain.
- [Decoding spoken phonemes from sensorimotor cortex with High-Density ECoG grids](../decoding-spoken-phonemes-from-sensorimotor-cortex-with-high-density-ecog-grids/) (2018). Spatiotemporal templates on HD-ECoG reuse the group's gesture decoder; the density claim is untested: standard. Voice-onset and rest anchoring confound the temporal gain.
- [Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features](../inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features/) (2018). Covariance tangent-space + RVM is new to imagined-speech EEG but beats only at-chance baselines; evaluation is behind: no test against chance, which 3 of 7 priors ran.
- [Real-time classification of auditory sentences using evoked cortical activity in humans](../real-time-classification-of-auditory-sentences-using-evoked-cortical-activity/) (2018). First online sentence classifier from brain signals, standard across signals; template and phone-scoring decoders standard; tests only re-identify ten training recordings.
- [Speech Recognition via fNIRS Based Brain Signals](../speech-recognition-via-fnirs-based-brain-signals/) (2018). Sensor, per-listener alignment and time-segment output are standard, the latter two following an earlier fMRI model; evaluation is behind: one hearing makes classes equal time.
- [A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG](../a-novel-deep-learning-architecture-for-decoding-imagined-speech-from-eeg/) (2019). 71.8% on imagined 'in' vs 'cooperate', below the 77.6% best prior; later work tops 90%. Splitting channels into voted samples is new, but no test shows it helps.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

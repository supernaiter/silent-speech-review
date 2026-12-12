# Visual recognition of continuous Cued Speech using a tandem CNN-HMM approach

Liu, Hueber, Feng, Beautemps. Interspeech 2018, pp. 2643-2647. [doi:10.21437/Interspeech.2018-2434](https://doi.org/10.21437/Interspeech.2018-2434)

## Verdict

When it appeared, this was the first phoneme decoder for connected cued speech sentences from unmarked video, at 73.3% correctness and 61.5% accuracy without lexicon or language model [[1]](#ref-1); the one earlier continuous cued speech decoder reached 82.9% correctness, but on 50 marker-tracked words and short phrases [[2]](#ref-2), and on the same French corpus the best later system reports 24.8% error against this paper's 38.5% [[3]](#ref-3)<!--calc-->. The visual front end (M06) is ahead as a first demonstration: lip and hand crops encoded by small CNNs replace the painted lips and finger marks of all 5 earlier recognisers (Appendix), though the CNN-HMM tandem is carried over from the co-author's lip-reading system [[4]](#ref-4). The training material (M01) is ahead by design: none of the 5 decoded connected sentences (Appendix), and the released corpus became the French benchmark. The strongest overreach is Sec. 3.3, which sets 73.3% against 74.0% from a differently described task and leaves out the 82.9% of the paper's own seventh reference. The claim that middle fusion beats early fusion rests on a 3.1-point accuracy gap inside the paper's own interval of about 4% (Table 2)<!--calc-->.

## Against the field, component by component

### M06 Processing: unmarked lip and hand crops with CNN features

**Usual approach:** All 5 earlier recognisers (Appendix) read lip contours from lips painted blue [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), and the two that decode hand and lips together read finger coordinates from colour marks [[8]](#ref-8), [[2]](#ref-2). The paper feeds 64 x 64 grey-scale lip and hand crops to two-layer CNNs, adds the hand-crop centre as a position cue, and decodes with triphone HMMs (Sec. 2.1-2.2).

**State of the art:** EcoCued (2024) [later], 24.8% error on the same corpus with a random 4:1 sentence-disjoint split [[3]](#ref-3), against 38.5% here<!--calc-->; later systems still read crops [[9]](#ref-9) or hand and lip landmarks [[10]](#ref-10).

The CNN carries the result: on the same crops it lifts accuracy from 36.5% (PCA) to 61.5% in the 3-stream system (Table 2), 25 points against an interval of about 4%<!--calc-->. Part of that is supervision: the CNNs learn viseme and hand-cue labels, PCA none (Sec. 2.1.3). CNN against PCA under an HMM-GMM decoder with early and middle fusion is the design of [[4]](#ref-4); what is new is its transfer to unmarked hand cues. Multistream fusion is not new either: [[8]](#ref-8) reached 95.2% on 50 isolated words with it (Table 1). The 9.6-point gap to the 82.9% marker-based decoder<!--calc--> is not the cost of dropping marks: that system decoded 31 monophones over 50 repeated items [[2]](#ref-2). Hand position is the weak point: a [later] study by the same first author reaches 76.63% correctness, up from 72.04%, only with ground-truth hand positions [[11]](#ref-11). Verdict: ahead by first demonstration; the closest priors [[8]](#ref-8), [[2]](#ref-2) need marks.

### M01 Training material: connected sentences

**Usual approach:** Earlier recognisers used vowels or CV syllables at known instants [[6]](#ref-6), [[7]](#ref-7), 50 isolated words [[8]](#ref-8), or 50 words and short phrases decoded as phoneme strings [[2]](#ref-2); 0 of 5 used connected sentences (Appendix). The paper records 238 sentences twice from one hearing professional cuer and releases them (Sec. 3.1).

**State of the art:** EcoCued (2024), 24.8% error [[3]](#ref-3); 74.2% accuracy with an audio teacher on an 80/10/10 split (2021) [[12]](#ref-12), both [later].

The authors' statement (Sec. 1) that continuous cued sentences had not been decoded before holds for all 5 read priors (Appendix). The limit is the single hearing cuer: the 2012 decoder had already tested a deaf cuer, at 81.5% [[2]](#ref-2), and the authors list more speakers as future work (Sec. 4). Verdict: ahead by design (0 of 5, Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 238 connected sentences, recorded twice, released | Isolated tokens or words (4) | 24.8% error, same corpus [[3]](#ref-3) | ahead |
| M02 Training-only supervision | Audio phoneme boundaries, hand boundaries extended one phoneme back | Audio-derived phonetic segmentation | – | standard |
| M03 Training and adaptation | Supervised CNNs; HMM-GMM training | HMM training | – | standard |
| M04 Use-time action | One hearing professional cuer | One or two cuers | – | standard |
| M05 Sensors | RGB video, 50 fps, 720 x 576 | Video of a marked cuer | – | standard |
| M06 Processing and decoding | Unmarked lip and hand crops, CNN features, 3-stream triphone HMM | Contour or marker parameters from marked video (5) | 24.8% error, same corpus [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | No lexicon or language model | No lexicon or language model | – | standard |
| M08 Output | Phoneme sequence | Phoneme or word labels | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Automatic transcription, manually post-checked | Corpus transcriptions | – | standard |
| M12 Evaluation | 10 sentence-disjoint partitions; spread not given | Not counted | – | not reported |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- **Comparison with earlier work (Sec. 3.3).** The 73.3% is called comparable to the 74.0% of [[13]](#ref-13), described there as isolated-word data, while Sec. 1 describes the same work as isolated phonemes with boundaries known at test. The 82.9% continuous result [[2]](#ref-2), cited in Sec. 1, is not compared, and correctness ignores the insertions that put accuracy about 10% lower (Sec. 3.3). The authors concede that a fair comparison is difficult across corpora, and still call the system "a good candidate" for practical use (Sec. 4) on one hearing cuer.
- **Middle over early fusion (Sec. 3.3).** S3CNN beats S2CNN by 3.1 accuracy points (58.4 to 61.5) and 5.0 correctness points (Table 2)<!--calc-->, against an interval of about 4%. No spread over the 10 partitions is given; for a later 3-stream system on this corpus the partitions ranged from 68.52% to 72.33% [[14]](#ref-14)<!--calc-->, wider than the gap. The stated validation of separate lip and hand processing does not follow.
- **Labels.** A [later] transcription correction of this corpus raised one system by 6 points [[14]](#ref-14): first-release scores carry label noise.

## What the field needs next

- M12: per-partition scores and paired tests for every architecture comparison on this corpus.
- M01: connected sentences from several cuers, deaf cuers included, with held-out-cuer tests.
- M06: hand-cue CNNs trained on plain audio boundaries, the extended boundaries of Sec. 2.1.3 and learned alignments.

## Questions for the authors

- Are the Table 2 values means over the 10 partitions, and what is their spread?
- Which condition of the 74.0% comparison applies: isolated phonemes with known boundaries, or isolated words?
- Why is the 82.9% continuous result not compared?
- Were stream weights tuned on data disjoint from each test partition?

## Appendix: literature search

**Population (both topics).** Automatic cued speech recognisers first public before 2018-03, from the 165 candidates of the topic table (keyword matches in 44 unique studies, main text, plus 103 further entries naming cued speech), each with an include or exclude decision, and the target's reference list. Included: 5 unique prior systems [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2); 2 decode hand and lips together. Target references without source text, excluded from the count: Heracleous et al. 2010 [[13]](#ref-13) (painted lips and hand marks, target Sec. 1), Burger et al. 2005 (colour glove) and Caplier et al. 2004 (static hand classification). Same-group 2009-2010 papers in Signal Processing Letters, VECIMS and ICPR are not counted. Concurrent: Liu et al., ICASSP 2018 (hand position recognition). Known-item recall 1.0 (1 of 1 cited recogniser present).

**M06 / cued-speech-visual-input-region.** Inclusion rule: systems classified by the visual region their streams read (lip contours or marker parameters; lip and/or hand crops; landmark coordinates; the whole upper-body frame), population as above. Counts: slot-filled 7,345 unique studies; keyword matches 44 unique studies (main text). Usual design at the target's date (confirmed): contour or marker parameters from marked video 5 of 5; crops from unmarked video 0 of 5. Later systems in the topic table [[10]](#ref-10), [[9]](#ref-9) are not counted. Read: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2), [[3]](#ref-3). Known-item recall 1.0.

**M01 / cued-speech-recognition-material.** Inclusion rule: systems classified by material and decoded unit (isolated vowels or CV syllables at known instants; isolated words; continuous decoding of isolated words or short phrases; continuous decoding of connected sentences; sentences used only to extract tokens at known instants count as isolated tokens), population as above. Counts: slot-filled 3,882 unique studies; keyword matches 44 unique studies (main text). Usual design at the target's date (confirmed): isolated tokens or words 4 of 5; continuous decoding of words and short phrases 1; connected sentences 0. Read: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2), [[3]](#ref-3). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, L., Hueber, T., Feng, G., Beautemps, D. “Visual recognition of continuous Cued Speech using a tandem CNN-HMM approach.” *Interspeech 2018*, 2018, 2643-2647. doi:[10.21437/Interspeech.2018-2434](https://doi.org/10.21437/Interspeech.2018-2434). [wiki: isca-liu18h-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h-cuedspeech/article.md) [wiki: isca-liu18h_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h_cuedspeech/article.md)
2. <a id="ref-2"></a>Heracleous, P., Beautemps, D., Hagita, N. “Continuous Phoneme Recognition in Cued Speech for French.” *20th European Signal Processing Conference (EUSIPCO 2012)*, 2012, 2090-2093. <https://new.eurasip.org/Proceedings/Eusipco/Eusipco2012/Conference/papers/1569574337.pdf>
3. <a id="ref-3"></a>Liu, L., Liu, L., Li, H. “Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 1559-1572. doi:[10.1109/TASLP.2024.3363446](https://doi.org/10.1109/TASLP.2024.3363446). arXiv:[2401.17604](https://arxiv.org/abs/2401.17604). [later] [wiki: arxiv-2401.17604](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.17604/article.md)
4. <a id="ref-4"></a>Tatulli, E., Hueber, T. “Feature extraction using multimodal convolutional neural networks for visual speech recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2017)*, 2017, 2971-2975. doi:[10.1109/ICASSP.2017.7952701](https://doi.org/10.1109/ICASSP.2017.7952701). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition) [wiki: icassp2017-tatulli-multimodal-cnn-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2017-tatulli-multimodal-cnn-vsr/article.md)
5. <a id="ref-5"></a>Aboutabit, N., Beautemps, D., Besacier, L. “Characterization of Cued Speech Vowels from the Inner Lip Contour.” *Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-309](https://doi.org/10.21437/Interspeech.2006-309). [wiki: isca-aboutabit06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit06_interspeech/article.md)
6. <a id="ref-6"></a>Aboutabit, N., Beautemps, D., Clarke, J., Besacier, L. “A HMM recognition of consonant-vowel syllables from lip contours: the Cued Speech case.” *Interspeech 2007*, 2007, 646-649. doi:[10.21437/Interspeech.2007-280](https://doi.org/10.21437/Interspeech.2007-280). [wiki: isca-aboutabit07-cued](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit07-cued/article.md) [wiki: isca-aboutabit07_cuedcv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit07_cuedcv/article.md) [wiki: isca-aboutabit07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit07_interspeech/article.md)
7. <a id="ref-7"></a>Aboutabit, N., Beautemps, D., Mathieu, O., Besacier, L. “Feature adaptation of hearing-impaired lip shapes: the vowel case in the Cued Speech context.” *Interspeech 2008*, 2008, 2843-2846. doi:[10.21437/Interspeech.2008-694](https://doi.org/10.21437/Interspeech.2008-694). [wiki: isca-aboutabit08_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit08_cuedspeech/article.md) [wiki: isca-aboutabit08_cuedvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit08_cuedvowel/article.md)
8. <a id="ref-8"></a>Heracleous, P., Beautemps, D., Aboutabit, N. “Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects.” *Interspeech 2009*, 2009, 1383-1386. doi:[10.21437/Interspeech.2009-427](https://doi.org/10.21437/Interspeech.2009-427). [wiki: isca-heracleous09_cuedrecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_cuedrecog/article.md) [wiki: isca-heracleous09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_interspeech/article.md)
9. <a id="ref-9"></a>Zhang, Y., Liu, L., Liu, L. “Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation.” *Proceedings of the 31st ACM International Conference on Multimedia (MM '23)*, 2023, 8781-8789. doi:[10.1145/3581783.3612134](https://doi.org/10.1145/3581783.3612134). arXiv:[2308.03432](https://arxiv.org/abs/2308.03432). [later] [wiki: arxiv-2308.03432](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.03432/article.md)
10. <a id="ref-10"></a>Sankar, S., Beautemps, D., Elisei, F., Perrotin, O., Hueber, T. “Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding.” *Interspeech 2023*, 2023, 4978-4982. doi:[10.21437/Interspeech.2023-1669](https://doi.org/10.21437/Interspeech.2023-1669). arXiv:[2306.08290](https://arxiv.org/abs/2306.08290). [later] [wiki: arxiv-2306.08290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.08290/article.md) [wiki: isca-sankar23-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sankar23-cuedspeech/article.md) [wiki: isca-sankar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sankar23_interspeech/article.md)
11. <a id="ref-11"></a>Liu, L., Feng, G., Beautemps, D., Zhang, X. “Re-synchronization using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition.” *IEEE Transactions on Multimedia*, 2021, 23, 292-305. doi:[10.1109/TMM.2020.2976493](https://doi.org/10.1109/TMM.2020.2976493). arXiv:[2001.00854](https://arxiv.org/abs/2001.00854). [later] [wiki: arxiv-2001.00854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00854/article.md)
12. <a id="ref-12"></a>Wang, J., Tang, Z., Li, X., Yu, M., Fang, Q., Liu, L. “Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition.” *Interspeech 2021*, 2021, 2986-2990. doi:[10.21437/Interspeech.2021-432](https://doi.org/10.21437/Interspeech.2021-432). arXiv:[2106.13686](https://arxiv.org/abs/2106.13686). [later] [wiki: arxiv-2106.13686-cmkdcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.13686-cmkdcs/article.md)
13. <a id="ref-13"></a>Heracleous, P., Beautemps, D., Aboutabit, N. “Cued Speech automatic recognition in normal-hearing and deaf subjects.” *Speech Communication*, 2010, 52, 504-512. doi:[10.1016/j.specom.2010.03.001](https://doi.org/10.1016/j.specom.2010.03.001).
14. <a id="ref-14"></a>Sankar, S., Beautemps, D., Hueber, T. “Multistream Neural Architectures for Cued Speech Recognition Using a Pre-trained Visual Feature Extractor and Constrained CTC Decoding.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2022)*, 2022, 8477-8481. doi:[10.1109/ICASSP43922.2022.9746976](https://doi.org/10.1109/ICASSP43922.2022.9746976). arXiv:[2204.04965](https://arxiv.org/abs/2204.04965). [later] [wiki: arxiv-2204.04965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.04965/article.md)

# Multistream Neural Architectures for Cued Speech Recognition Using a Pre-trained Visual Feature Extractor and Constrained CTC Decoding

Sanjana Sankar, Denis Beautemps, Thomas Hueber. ICASSP 2022, pp. 8477-8481 (first public April 2022). [DOI 10.1109/ICASSP43922.2022.9746976](https://doi.org/10.1109/ICASSP43922.2022.9746976) · [arXiv 2204.04965](https://arxiv.org/abs/2204.04965)

## Verdict

On the original one-cuer French corpus, the paper's 64.9% phoneme accuracy on a sentence-ordered split [[1]](#ref-1) was below the best earlier result, 79% from cross-modal distillation (77% for its plain CTC student) [[2]](#ref-2), and level with the group's 2018 CNN-HMM at 61.5% within the stated 4% interval [[3]](#ref-3); today the best there is 24.8% phoneme-level error on a sentence-disjoint split, about 75% accuracy [[4]](#ref-4)<!--calc-->. No changed component is ahead. The landmark front end (M06) replaces the CNN crops of all 8 earlier recognisers (Appendix), but coordinate inputs came earlier [[5]](#ref-5), [[6]](#ref-6) and no run isolates it. Lexicon-constrained decoding (M07) gives no gain, and word-level cued speech recognition dates from 2009 [[5]](#ref-5). The useful result is that shuffled splits add more than 8 points (Sec. 3.4); the 6-point gain from corrected transcriptions (M11) is scored on corrected test references. The abstract's claim to beat the earlier CNN-HMM rests on 3.4 points, inside that interval, with more training data<!--calc-->.

## Against the field, component by component

### M06 Processing: pre-trained landmark front end

**Usual approach:** all 8 earlier recognisers in the collection read CNN features of hand and lip crops [[3]](#ref-3), [[2]](#ref-2) or marker and contour parameters [[5]](#ref-5); none feeds a pose tracker's landmarks (Appendix). The paper feeds 42 lip and 21 hand landmarks plus a fingertip stream (Sec. 2).

**State of the art:** 24.8% phoneme-level error (2024) on this corpus from a fusion transformer on segmented crops [[4]](#ref-4); the paper's decoder is the 77.5% baseline of the group's [later] CSF22 study [[7]](#ref-7).

Coordinate input was not new: finger-marker coordinates fed a 2009 recogniser [[5]](#ref-5), and an uncited 2021 system combined 3D joint embeddings with CTC, as its authors state in a [later] paper [[8]](#ref-8). A segmentation-free CTC student also existed [[2]](#ref-2). That the extractor "allowed to reduce the complexity" of the decoder (Sec. 4) is untested: Table 1 has no CNN-feature row with the Bi-GRU decoder. The fingertip stream does help: 70.9% vs 63.5% for two streams (Sec. 3.4). Verdict: standard.

### M07 Lexicon and output: constrained CTC and words

**Usual approach:** earlier continuous recognisers output phonemes with no lexicon [[3]](#ref-3), [[2]](#ref-2); the paper adds token passing over the 1,105 corpus words (Sec. 3.2).

**State of the art:** 70.7% word accuracy (2023) on CSF22 with lexicon, 5-gram model and rescoring [[7]](#ref-7).

Even a lexicon holding every test word changes little (70.2% vs 70.9%; word correctness ∼25%, Sec. 3.4). The [later] study explains it: CSF18 sentences "are not suitable for recognition" with a statistical language model, and on CSF22 a 5-gram model lifted word accuracy from 27.7% (lexicon only) to 52.9% [[7]](#ref-7), as the authors anticipated (Sec. 3.4). "All previous studies in ACSR focus on phonetic decoding" (Sec. 1) is wrong: Heracleous et al. recognised 50 isolated words at 95.2% [[5]](#ref-5). Verdict: standard.

### M11 Reference construction: relabelled transcriptions

**Usual approach:** the corpus transcription was "manually post-checked to adapt it to the pronunciation of the CS interpreter" [[3]](#ref-3); the paper relabels to the keys coded, adding 3 classes (Sec. 3.1).

**State of the art:** the best later result on this corpus (2024) uses its own set of 35 phonemes [[4]](#ref-4); the original has 34.

The 6-point gain (64.9% to 70.9%) is scored on relabelled test references, so recogniser and yardstick change together, and the 70.88% headline has no earlier counterpart. Verdict: standard.

### M12 Evaluation: the split and the comparisons on it

**Usual approach:** the 2018 baseline already removed each test sentence from training over 10 random partitions [[3]](#ref-3); Wang et al.'s 80/10/10 parts "do not overlap", with repeated sentences not addressed [[2]](#ref-2).

**State of the art:** 24.8% phoneme-level error (2024) on a 4:1 split "without repeated sentences" [[4]](#ref-4).

Measuring the shuffling gain (64.9% to 77.1%, 70.9% to 79.2%) is the paper's lasting contribution, and the authors warn about it (Sec. 3.4), but their comparisons do not follow it. The CNN-HMM lead is 3.4 points against Table 1's 61.5% or 4.8 against the text's 60.1%, inside or at the 4% interval, with about 64% of sentences for training in 2018 against 90% here<!--calc-->. Table 1 quotes 74.2% for Wang and colleagues, their best frame-level figure; their sequence-level models reached 77% and 79% [[2]](#ref-2), above the paper's 64.9% and its shuffled 77.1%. Verdict: standard; this undoes "outperforms our previous CNN-HMM decoder" (Abstract).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | French one-cuer corpus, 238 sentences recorded twice | One-cuer read sentences | – | standard |
| M02 Training-only supervision | Phoneme sequences only | Phoneme labels | – | standard |
| M03 Training and adaptation | CTC from scratch on the corpus | Trained on the cued speech corpus | – | standard |
| M04 Use-time action | Cueing while speaking aloud | Cueing while speaking | – | standard |
| M05 Sensors | RGB video, 50 fps | RGB video | – | standard |
| M06 Processing and decoding | MediaPipe hand and lip landmarks, fingertip stream, multistream Bi-GRU | CNN crops or marker and contour parameters (8) | 24.8% phoneme CER, French one-cuer corpus [[4]](#ref-4) | standard |
| M07 Lexicon and LM | 1,105-word corpus lexicon; word output | No lexicon or language model | 70.7% word accuracy with 5-gram LM, CSF22 [[7]](#ref-7) | standard |
| M08 Output | Phoneme sequence, words from the lexicon | Phoneme sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Relabelled to the coded keys (3 added classes) | Phonetised text, checked against the cuer's speech | – | standard |
| M12 Evaluation | Sentence-ordered 10 folds; shuffled split as contrast | Sentence-disjoint random splits | 24.8% phoneme CER, sentence-disjoint 4:1 split [[4]](#ref-4) | standard |
| M13 Device and cost | Called light; no size or run time | Not reported | – | not reported |

## Where the claims outrun the evidence

- "Competes with more complex baselines" (Abstract): 9.3 points below the distillation figure the paper quotes, and further below 79% [[2]](#ref-2)<!--calc-->.
- The CNN-HMM is 60.1% in Sec. 3.4 but 61.5% in Table 1.
- "Light architecture" (Sec. 1) comes with no parameter count or run time.

## What the field needs next

- M06: the Bi-GRU CTC decoder on 2018 CNN features and on landmarks, same folds.
- M11: both transcriptions scored against one reference set.
- M12: distillation [[2]](#ref-2) rerun on the corrected corpus with sentence-disjoint folds, as the authors propose (Sec. 3.4).

## Questions for the authors

- Do both recordings of a sentence fall in the same fold?
- Which data decide early stopping (patience 10, Sec. 3.2)?
- Was the CNN-HMM rerun on your folds, and is it 60.1% or 61.5%?

## Appendix: literature search

**Population.** Automatic cued speech recognisers (hand cues, lips or both, from video to phonemes, syllables or words), first public before 2021-10, six months before the target; versions count once. Cue synthesis, perception and neuroimaging studies, temporal segmentation without recognition and system definitions are excluded. 8 unique prior systems in the collection, 4 of them decoding hand and lips together<!--calc-->; no concurrent system. Cited by the target without source text, excluded from the count: Heracleous et al. 2010 and 2012 (marker-based), Liu et al. 2018 ICASSP (hand-position classifier) and Papadimitriou and Potamianos 2021 EUSIPCO (CNN on hand and mouth crops). Not cited and without source text: Papadimitriou et al. 2021 UAHCI [[6]](#ref-6), 3D joint embeddings with CTC as described by its authors [[8]](#ref-8).

**M06 / cued-speech-pose-feature-representation.** Inclusion rule: systems classified by the pose representation fed to the recogniser: no multi-joint pose features (hand position alone does not count), landmark coordinates, joint-rotation parameters. Counts: slot-filled 7,345 unique studies; keyword matches 44 unique studies (main text). At the target's date (confirmed): no tracker-derived multi-joint coordinates 8 of 8 prior systems; landmark coordinates 0; joint rotations 0. Nearest designs: finger-marker coordinates [[5]](#ref-5); 3D joint embeddings [[6]](#ref-6). Read: [[3]](#ref-3), [[2]](#ref-2), [[5]](#ref-5), [[8]](#ref-8), [[4]](#ref-4), [[7]](#ref-7). Known-item recall 1.0 (3 of 3 cited recognisers in the collection).

**M07, M11, M12.** No count; positions rest on the papers read above.

## References

Numbered by first citation. BibTeX in the same order and keys: [multistream-neural-architectures-for-cued-speech-recognition-using-a-pre-trained-visual-feature-extr.bib](multistream-neural-architectures-for-cued-speech-recognition-using-a-pre-trained-visual-feature-extr.bib).

1. <a id="ref-1"></a>Sankar, S., Beautemps, D., Hueber, T. “Multistream Neural Architectures for Cued Speech Recognition Using a Pre-trained Visual Feature Extractor and Constrained CTC Decoding.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2022)*, 2022, 8477-8481. doi:[10.1109/ICASSP43922.2022.9746976](https://doi.org/10.1109/ICASSP43922.2022.9746976). arXiv:[2204.04965](https://arxiv.org/abs/2204.04965). [wiki: arxiv-2204.04965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.04965/article.md)
2. <a id="ref-2"></a>Wang, J., Tang, Z., Li, X., Yu, M., Fang, Q., Liu, L. “Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition.” *Interspeech 2021*, 2021, 2986-2990. doi:[10.21437/Interspeech.2021-432](https://doi.org/10.21437/Interspeech.2021-432). arXiv:[2106.13686](https://arxiv.org/abs/2106.13686). [wiki: arxiv-2106.13686-cmkdcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.13686-cmkdcs/article.md)
3. <a id="ref-3"></a>Liu, L., Hueber, T., Feng, G., Beautemps, D. “Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach.” *Interspeech 2018*, 2018, 2643-2647. doi:[10.21437/Interspeech.2018-2434](https://doi.org/10.21437/Interspeech.2018-2434). [wiki: isca-liu18h_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h_cuedspeech/article.md) [wiki: isca-liu18h-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h-cuedspeech/article.md)
4. <a id="ref-4"></a>Liu, L., Liu, L., Li, H. “Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 1559-1572. doi:[10.1109/TASLP.2024.3363446](https://doi.org/10.1109/TASLP.2024.3363446). arXiv:[2401.17604](https://arxiv.org/abs/2401.17604). [later] [wiki: arxiv-2401.17604](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.17604/article.md)
5. <a id="ref-5"></a>Heracleous, P., Beautemps, D., Aboutabit, N. “Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects.” *Interspeech 2009*, 2009, 1383-1386. doi:[10.21437/Interspeech.2009-427](https://doi.org/10.21437/Interspeech.2009-427). [wiki: isca-heracleous09_cuedrecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_cuedrecog/article.md) [wiki: isca-heracleous09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_interspeech/article.md)
6. <a id="ref-6"></a>Papadimitriou, K., Parelli, M., Sapountzaki, G., Pavlakos, G., Maragos, P., Potamianos, G. “Multimodal Fusion and Sequence Learning for Cued Speech Recognition from Videos.” *Universal Access in Human-Computer Interaction (UAHCI 2021), LNCS 12769*, 2021, 277-290. doi:[10.1007/978-3-030-78095-1_21](https://doi.org/10.1007/978-3-030-78095-1_21).
7. <a id="ref-7"></a>Sankar, S., Beautemps, D., Elisei, F., Perrotin, O., Hueber, T. “Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding.” *Interspeech 2023*, 2023, 4978-4982. doi:[10.21437/Interspeech.2023-1669](https://doi.org/10.21437/Interspeech.2023-1669). arXiv:[2306.08290](https://arxiv.org/abs/2306.08290). [later] [wiki: arxiv-2306.08290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.08290/article.md) [wiki: isca-sankar23-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sankar23-cuedspeech/article.md) [wiki: isca-sankar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sankar23_interspeech/article.md)
8. <a id="ref-8"></a>Papadimitriou, K., Potamianos, G. “A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition.” *Interspeech 2025*, 2025, 4543-4547. doi:[10.21437/Interspeech.2025-2195](https://doi.org/10.21437/Interspeech.2025-2195). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition) [wiki: isca-papadimitriou25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-papadimitriou25_interspeech/article.md)

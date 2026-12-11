# Multistream Neural Architectures for Cued Speech Recognition Using a Pre-trained Visual Feature Extractor and Constrained CTC Decoding

Sanjana Sankar, Denis Beautemps, Thomas Hueber. ICASSP 2022, pp. 8477-8481 (first public April 2022). [DOI 10.1109/ICASSP43922.2022.9746976](https://doi.org/10.1109/ICASSP43922.2022.9746976) · [arXiv 2204.04965](https://arxiv.org/abs/2204.04965)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | French one-cuer corpus, 238 sentences recorded twice | One-cuer read sentences |  | ● Standard (Existing corpus.) |
| M02 Teacher signal | Phoneme sequences only | Phoneme labels |  | ● Standard (As in CTC recognisers.) |
| M03 Train / calibrate | CTC from scratch on the corpus | Trained on the cued speech corpus |  | ● Standard (No pre-training or teacher.) |
| M04 Use-time act | Cueing while speaking aloud | Cueing while speaking |  | ● Standard (As recorded.) |
| M05 Sensing | RGB video, 50 fps | RGB video |  | ● Standard (No markers.) |
| M06 Decoding | MediaPipe hand and lip landmarks, fingertip stream, multistream Bi-GRU | CNN crops or marker and contour parameters | 8 of 8 | ● Standard (Front end not isolated; finger-marker coordinates existed (2009).) |
| M07 Runtime aids | 1,105-word corpus lexicon; word output | No lexicon or language model |  | ● Standard (No gain; isolated words recognised in 2009.) |
| M08 Output | Phoneme sequence, words from the lexicon | Phoneme sequence |  | ● Standard (Words via the lexicon.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Relabelled to the coded keys (3 added classes) | Phonetised text, checked against the cuer's speech |  | ● Standard (Gain scored on relabelled test references.) |
| M12 Evaluation | Sentence-ordered 10 folds; shuffled split as contrast | Sentence-disjoint random splits |  | ● Standard (Lead over 2018 system inside the 4% interval.) |
| M13 Hardware & limits | Called light; no size or run time | Not reported |  | ✕ Not reported (Lightness claimed, not measured.) |

</details>

## Verdict

On the original one-cuer French corpus the paper was level with the best earlier results within its stated 4% interval, matched by split: 77.1% phoneme accuracy on a shuffled split [[1]](#ref-1) against 79.6% [[2]](#ref-2) and 79% [[3]](#ref-3) on random splits, and 64.9% on a sentence-ordered split against 61.5% on sentence-disjoint splits [[4]](#ref-4)<!--calc-->; today 79.6% is still the best on the original transcription among the works compared, and EcoCued's 24.8% error [[5]](#ref-5) uses a 35-phoneme relabelling. No changed component is ahead. The landmark front end (M06) replaces the CNN crops or marker and contour parameters of all 8 earlier recognisers (Appendix), but finger-marker coordinates came earlier [[6]](#ref-6) and no run isolates the front end. Lexicon-constrained decoding (M07) gives no gain; isolated-word recognition dates from 2009 [[6]](#ref-6). The useful result is that shuffled splits add more than 8 points (Sec. 3.4), while the 6-point gain from corrected transcriptions (M11) is scored on corrected test references. The abstract's claims rest on the 70.88% relabelled figure; on matched references the margins are +3.4 over the CNN-HMM, inside the interval, and −9.3 against the distillation figure, as the authors concede (Sec. 3.4)<!--calc-->.

## Against the field, component by component

### M06 Processing: pre-trained landmark front end

**Usual approach:** all 8 earlier recognisers in the collection read CNN features of hand and lip crops [[4]](#ref-4), [[3]](#ref-3) or marker and contour parameters [[6]](#ref-6); none feeds a pose tracker's landmarks (Appendix). The paper feeds 42 lip and 21 hand landmarks plus a fingertip stream (Sec. 2).

**State of the art:** 79.6% accuracy (2021) on this corpus from CNN hand-shape features on a random split [[2]](#ref-2); the paper's decoder is the 77.5% baseline of the group's [later] CSF22 study [[7]](#ref-7).

Coordinate input was not new: finger-marker coordinates fed a 2009 recogniser [[6]](#ref-6), and an uncited 2021 British English system used 3D joint embeddings with CTC, by its authors' [later] account [[8]](#ref-8). That the extractor "allowed to reduce the complexity" of the decoder (Sec. 4) is untested: Table 1 has no CNN-feature row with the Bi-GRU decoder. Verdict: standard.

### M07 Lexicon and output: constrained CTC and words

**Usual approach:** earlier continuous recognisers output phonemes [[4]](#ref-4), [[3]](#ref-3); the paper adds token passing over the 1,105 corpus words (Sec. 3.2).

**State of the art:** 58.5% word accuracy (2023) on CSF22 with lexicon, 5-gram model and GPT-2 rescoring [[7]](#ref-7).

Even a lexicon holding every test word changes little (70.2% vs 70.9%; word correctness ∼25%, Sec. 3.4). The [later] study explains it: CSF18 sentences "are not suitable for recognition" with a statistical language model, and on CSF22 a 5-gram model lifted word accuracy from 27.7% (lexicon only) to 52.9% [[7]](#ref-7), as the authors anticipated (Sec. 3.4). "All previous studies in ACSR focus on phonetic decoding" (Sec. 1) is overstated: Heracleous et al. recognised 50 isolated words at 95.2% [[6]](#ref-6); word decoding of continuous cued sentences is new here. Verdict: standard.

### M11 Reference construction: relabelled transcriptions

**Usual approach:** the corpus transcription was "manually post-checked to adapt it to the pronunciation of the CS interpreter" [[4]](#ref-4); the paper relabels to the keys coded, adding 3 classes (Sec. 3.1).

**State of the art:** the best later result on this corpus (2024) uses its own set of 35 phonemes [[5]](#ref-5); the original has 34.

The 6-point gain (64.9% to 70.9%) is scored on relabelled test references, so recogniser and yardstick change together, and the 70.88% headline has no earlier counterpart. Verdict: standard.

### M12 Evaluation: the split and the comparisons on it

**Usual approach:** the 2018 baseline removed each test sentence from training over 10 random partitions [[4]](#ref-4), as did the same group's TMM system [[9]](#ref-9); the 2021 random splits do not address repeated sentences [[3]](#ref-3), [[2]](#ref-2).

**State of the art:** 24.8% phoneme-level error (2024) on a 4:1 split "without repeated sentences", with 35 phonemes and copied baselines [[5]](#ref-5).

Measuring the shuffling gain (64.9% to 77.1%, 70.9% to 79.2%) is the paper's lasting contribution, and the authors warn about it (Sec. 3.4), but Table 1 lists the 2021 distillation system as unshuffled at 74.2%, its best frame-level figure; its sequence-level models reached 77% and 79% [[3]](#ref-3). The 2018 CNN-HMM trained on about 64% of sentences, against 90% here<!--calc-->. Verdict: standard; this undoes "outperforms our previous CNN-HMM decoder" (Abstract).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | French one-cuer corpus, 238 sentences recorded twice | One-cuer read sentences | – | standard |
| M02 Training-only supervision | Phoneme sequences only | Phoneme labels | – | standard |
| M03 Training and adaptation | CTC from scratch on the corpus | Trained on the cued speech corpus | – | standard |
| M04 Use-time action | Cueing while speaking aloud | Cueing while speaking | – | standard |
| M05 Sensors | RGB video, 50 fps | RGB video | – | standard |
| M06 Processing and decoding | MediaPipe hand and lip landmarks, fingertip stream, multistream Bi-GRU | CNN crops or marker and contour parameters (8) | 79.6% phoneme accuracy, French one-cuer corpus, random 80/20 split [[2]](#ref-2) | standard |
| M07 Lexicon and LM | 1,105-word corpus lexicon; word output | No lexicon or language model | 58.5% word accuracy, CSF22, lexicon + 5-gram + GPT-2 rescoring [[7]](#ref-7) | standard |
| M08 Output | Phoneme sequence, words from the lexicon | Phoneme sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Relabelled to the coded keys (3 added classes) | Phonetised text, checked against the cuer's speech | – | standard |
| M12 Evaluation | Sentence-ordered 10 folds; shuffled split as contrast | Sentence-disjoint random splits | – | standard |
| M13 Device and cost | Called light; no size or run time | Not reported | – | not reported |

## Where the claims outrun the evidence

- "Outperforms our previous CNN-HMM decoder and competes with more complex baselines" (Abstract) uses the relabelled 70.88%; the authors' own matched comparison is "significantly worse" (Sec. 3.4).
- The CNN-HMM is 60.1% in Sec. 3.4 but 61.5% in Table 1.
- "Light architecture" (Sec. 1) comes with no parameter count or run time.

## What the field needs next

- M06: the Bi-GRU CTC decoder on 2018 CNN features and on landmarks, same folds.
- M11: both transcriptions scored against one reference set.
- M12: distillation [[3]](#ref-3) rerun on the corrected corpus with sentence-disjoint folds, as the authors propose (Sec. 3.4).

## Questions for the authors

- Do both recordings of a sentence fall in the same fold?
- Which data decide early stopping (patience 10, Sec. 3.2)?
- Was the CNN-HMM rerun on your folds?

## Appendix: literature search

**Population.** Automatic cued speech recognisers (hand cues, lips or both, from video to phonemes, syllables or words), first public before 2021-10, six months before the target; versions count once. Cue synthesis, perception and neuroimaging studies, temporal segmentation without recognition and system definitions are excluded. 8 unique prior systems in the collection, 4 of them decoding hand and lips together<!--calc-->; no concurrent system. Cited by the target without source text, excluded from the count: Heracleous et al. 2010 and 2012 (marker-based), Liu et al. 2018 ICASSP (hand-position classifier) and Papadimitriou and Potamianos 2021 EUSIPCO (CNN on hand and mouth crops). 1 further known prior, not cited and without source text, excluded from the count: Papadimitriou et al. 2021 UAHCI [[10]](#ref-10), British English, 3D joint embeddings with CTC as described by its authors [[8]](#ref-8). Standing comparisons: random-split results [[2]](#ref-2), [[3]](#ref-3); sentence-disjoint accuracy [[4]](#ref-4); the TMM system [[9]](#ref-9) reports correctness only.

**M06 / cued-speech-pose-feature-representation.** Inclusion rule: systems classified by the pose representation fed to the recogniser: no multi-joint pose features (hand position alone does not count), landmark coordinates, joint-rotation parameters. Counts: slot-filled 7,345 unique studies; keyword matches 44 unique studies (main text). At the target's date (confirmed): no tracker-derived multi-joint coordinates 8 of 8 prior systems; landmark coordinates 0; joint rotations 0. Nearest designs: finger-marker coordinates [[6]](#ref-6); 3D joint embeddings [[10]](#ref-10). Read: [[4]](#ref-4), [[3]](#ref-3), [[2]](#ref-2), [[6]](#ref-6), [[8]](#ref-8), [[5]](#ref-5), [[7]](#ref-7). Known-item recall 1.0 (3 of 3 cited recognisers in the collection).

**M07, M11, M12.** No count; positions rest on the papers read above.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Sankar, S., Beautemps, D., Hueber, T. “Multistream Neural Architectures for Cued Speech Recognition Using a Pre-trained Visual Feature Extractor and Constrained CTC Decoding.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2022)*, 2022, 8477-8481. doi:[10.1109/ICASSP43922.2022.9746976](https://doi.org/10.1109/ICASSP43922.2022.9746976). arXiv:[2204.04965](https://arxiv.org/abs/2204.04965). [wiki: arxiv-2204.04965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.04965/article.md)
2. <a id="ref-2"></a>Wang, J., Gu, N., Yu, M., Li, X., Fang, Q., Liu, L. “An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech.” *Interspeech 2021*, 2021, 626-630. doi:[10.21437/Interspeech.2021-440](https://doi.org/10.21437/Interspeech.2021-440). arXiv:[2106.14016](https://arxiv.org/abs/2106.14016). [wiki: arxiv-2106.14016](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.14016/article.md)
3. <a id="ref-3"></a>Wang, J., Tang, Z., Li, X., Yu, M., Fang, Q., Liu, L. “Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition.” *Interspeech 2021*, 2021, 2986-2990. doi:[10.21437/Interspeech.2021-432](https://doi.org/10.21437/Interspeech.2021-432). arXiv:[2106.13686](https://arxiv.org/abs/2106.13686). [wiki: arxiv-2106.13686-cmkdcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.13686-cmkdcs/article.md)
4. <a id="ref-4"></a>Liu, L., Hueber, T., Feng, G., Beautemps, D. “Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach.” *Interspeech 2018*, 2018, 2643-2647. doi:[10.21437/Interspeech.2018-2434](https://doi.org/10.21437/Interspeech.2018-2434). [wiki: isca-liu18h_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h_cuedspeech/article.md) [wiki: isca-liu18h-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h-cuedspeech/article.md)
5. <a id="ref-5"></a>Liu, L., Liu, L., Li, H. “Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 1559-1572. doi:[10.1109/TASLP.2024.3363446](https://doi.org/10.1109/TASLP.2024.3363446). arXiv:[2401.17604](https://arxiv.org/abs/2401.17604). [later] [wiki: arxiv-2401.17604](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.17604/article.md)
6. <a id="ref-6"></a>Heracleous, P., Beautemps, D., Aboutabit, N. “Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects.” *Interspeech 2009*, 2009, 1383-1386. doi:[10.21437/Interspeech.2009-427](https://doi.org/10.21437/Interspeech.2009-427). [wiki: isca-heracleous09_cuedrecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_cuedrecog/article.md) [wiki: isca-heracleous09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_interspeech/article.md)
7. <a id="ref-7"></a>Sankar, S., Beautemps, D., Elisei, F., Perrotin, O., Hueber, T. “Investigating the dynamics of hand and lips in French Cued Speech using attention mechanisms and CTC-based decoding.” *Interspeech 2023*, 2023, 4978-4982. doi:[10.21437/Interspeech.2023-1669](https://doi.org/10.21437/Interspeech.2023-1669). arXiv:[2306.08290](https://arxiv.org/abs/2306.08290). [later] [wiki: arxiv-2306.08290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.08290/article.md) [wiki: isca-sankar23-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sankar23-cuedspeech/article.md) [wiki: isca-sankar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sankar23_interspeech/article.md)
8. <a id="ref-8"></a>Papadimitriou, K., Potamianos, G. “A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition.” *Interspeech 2025*, 2025, 4543-4547. doi:[10.21437/Interspeech.2025-2195](https://doi.org/10.21437/Interspeech.2025-2195). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition) [wiki: isca-papadimitriou25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-papadimitriou25_interspeech/article.md)
9. <a id="ref-9"></a>Liu, L., Feng, G., Beautemps, D., Zhang, X. “Re-synchronization Using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition.” *IEEE Transactions on Multimedia*, 2021, 23, 292-305. doi:[10.1109/TMM.2020.2976493](https://doi.org/10.1109/TMM.2020.2976493). arXiv:[2001.00854](https://arxiv.org/abs/2001.00854). [wiki: arxiv-2001.00854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00854/article.md)
10. <a id="ref-10"></a>Papadimitriou, K., Parelli, M., Sapountzaki, G., Pavlakos, G., Maragos, P., Potamianos, G. “Multimodal Fusion and Sequence Learning for Cued Speech Recognition from Videos.” *Universal Access in Human-Computer Interaction (UAHCI 2021), LNCS 12769*, 2021, 277-290. doi:[10.1007/978-3-030-78095-1_21](https://doi.org/10.1007/978-3-030-78095-1_21).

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
- [`components/M06/cued-speech-pose-feature-representation.csv`](../../components/M06/cued-speech-pose-feature-representation.csv): M06 topic "cued-speech-pose-feature-representation", every candidate paper with its decision (7345 slot-filled, 44 pattern match, usual design in 12, 3 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [EarCommand: "Hearing" Your Silent Speech Commands In Ear](../earcommand-hearing-your-silent-speech-commands-in-ear/) (2022). Earphone SSI senses ear-canal deformation with inaudible in-ear echoes to recognize silently mouthed commands; abstract reports 10.02% WER on 32 word commands and 12.33% on 25 sentence commands.
- [Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces](../ultrathin-crystalline-silicon-based-strain-gauges-with-deep-learning-algorithms-for-silent-speech-in/) (2022). Eight silicon strain channels and a 3D CNN are standard; two pooled speakers and no seeds put the test behind; a held-out set reaches 56% before adaptation.
- [EchoSpeech: Continuous Silent Speech Recognition on Minimally-obtrusive Eyewear Powered by Acoustic Sensing](../echospeech-continuous-silent-speech-recognition-on-minimally-obtrusive-eyewear-powered-by-acoustic/) (2023). Glasses-mounted inaudible FMCW sonar recognizes silent speech from facial skin echoes: 4.5% WER on 31 commands and 6.1% on connected digits in 12 users, with walking/noise tests and a 73.3 mW demo.
- [WESPER: Zero-shot and Realtime Whisper to Normal Voice Conversion for Whisper-based Speech Interactions](../wesper-zero-shot-and-realtime-whisper-to-normal-voice-conversion-for-whisper-based-speech-interactions/) (2023). WESPER cuts cloud-ASR WER on whisper from 44.7% to 26.7%, with no shared test against earlier converters; pair-free training was not new, and a recognizer fine-tuned on whisper gets 13.8%.
- [End-to-End Silent Speech Recognition with Acoustic Sensing](../end-to-end-silent-speech-recognition-with-acoustic-sensing/) (2021). Standard on sensing and decoding: phone-sonar phase features and an attention decoder work on 54 mouthed sentences of 29 words; the cross-user claim rests on tuning data that include the test users.
- [Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency](../ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency/) (2024). Standard sensor and decoder: one throat strain channel, small CNN. 95.25% on 20 words, with split grouping and production mode unstated, does not show silent, session-independent decoding.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Robust Face Frontalization For Visual Speech Recognition

Zhiqi Kang, Radu Horaud, Mostafa Sadeghi. ICCV Workshops (ICCVW), 2021. [doi:10.1109/ICCVW54120.2021.00281](https://doi.org/10.1109/ICCVW54120.2021.00281)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW and OuluVS2 (public) | Public read-speech or broadcast lip-reading corpora |  | ● Standard (No new recording.) |
| M02 Teacher signal | Word labels | Word classes |  | ● Standard (As in LRW.) |
| M03 Train / calibrate | Pre-trained lip reader of Ma et al., fine-tuned on frontalized clips | Training on the target corpus with the pipeline's own alignment |  | ● Standard (No fine-tuning control with the original alignment.) |
| M04 Use-time act | Voiced speech, video only | Voiced speech video |  | ● Standard (As in the field.) |
| M05 Sensing | One RGB camera; frontalized face, then mouth crop | Single camera, face or mouth crop |  | ● Standard (Frontalization tested on the 30-degree view only.) |
| M06 Decoding | Robust 3D landmark fit to a deformable face model, warp to frontal (published by the same group in 2020) | Single-camera deep lip readers: landmark alignment to a reference face, no 3D warp | 5 of 7 | ● Standard (Frontalizer predates the paper; on its own test it trails the alignment it replaces (82 vs 87; 85 vs 88).) |
| M07 Runtime aids | None (word classification) | None for word classification |  | – Not applicable (Word boundaries not mentioned.) |
| M08 Output | 500 word classes (100 in Appendix F.1) | 500 LRW word classes |  | ● Standard (100 classes in Appendix F.1; the two Table 3 rows may differ in class count.) |
| M09 Confirmation | None | None in offline benchmarks |  | – Not applicable (Offline study.) |
| M10 Correction | None | None in offline benchmarks |  | – Not applicable (Offline study.) |
| M11 Eval reference | Word labels; synchronized frontal camera as ZNCC reference | Corpus transcripts or labels |  | ● Standard (15 OuluVS2 speakers, 30-degree view.) |
| M12 Evaluation | Accuracy on 20 of 50 LRW test clips per word; one run per cell | Top-1 accuracy on the full LRW test set |  | ✕ Not reported (Test clips and run count unstated; the credited gain lacks a fine-tuning control.) |
| M13 Hardware & limits | Per-frame iterative fit; runtime not given | Not reported in most lip-reading studies |  | ✕ Not reported (Cost matters for video.) |

</details>

## Verdict

At publication the paper's lip reader with its frontalizer at test reached 85% word accuracy on 20 LRW test clips per word [[1]](#ref-1), below the 87% the same pre-trained model reaches on the same clips with its usual face alignment; on the full LRW test set that single model was reported at 87.9% [[2]](#ref-2), and LRW now stands at 93.2% without word boundaries [[3]](#ref-3). The one changed component, frontalization before the lip reader, is standard: the robust Student-t frontalizer and its ZNCC evaluation were already public in the authors' own 2020 preprint, which the paper does not cite [[4]](#ref-4), pose normalization before a lip reader dates back at least to virtual frontal views in 2011 [[5]](#ref-5), and in the paper's own Table 3 the frontalizer trails the alignment it replaces by 5 points on the pre-trained model and 3 points after fine-tuning<!--calc-->. The claim that the method "considerably improves the word classification score" holds only against three face-recognition frontalizers absent from the lip reader's training (Table 3), and the one cell above 87% was tested with the original alignment after fine-tuning that has no matched control. The OuluVS2 mouth-region similarity result (0.841 against 0.801 for the best competitor) continues the 2020 preprint's evaluation and involves no recogniser.

## Against the field, component by component

### M06 Processing: frontalization of the input face

**Usual approach:** Among 20 classified earlier recognisers that mention head pose, per-view models, linear mapping to another view and reference-face alignment tie at 5 each (Appendix). Single-camera deep lip readers align frames to a reference face by a similarity or affine transform (5 of 7, e.g. [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8)). The paper instead fits 68 3D landmarks to a deformable face model under a generalized Student-t error model and warps the image to a frontal view.

**State of the art:** LRW now reaches 93.2% without word boundaries, mean of three seeds (2024) [[3]](#ref-3). The authors' [later] extension (2022) repeats Table 3, 85% with the frontalizer at test against 87% unmodified and 88% with the original alignment [[9]](#ref-9), a replication.

Frontalizing before the lip reader was not new: Estellers and Thiran generated virtual frontal views by linear regression [[5]](#ref-5), Chao et al. used landmark-frontalized GRID mouth crops [[10]](#ref-10), and Cheng et al. describe a GAN mouth-crop frontalizer and fit a morphable model only to render training poses [[11]](#ref-11). The estimator, deformable fit and ZNCC benchmark appear in the authors' October 2020 preprint [[4]](#ref-4); new here is only placing that frontalizer before a deep lip reader, and on the paper's own test it loses. The paper calls the built-in step a 3D mapping (Sec. 4), but the pipeline papers align each frame "to a reference mean face shape" [[6]](#ref-6); the alignment wins, likely because the lip reader was trained on aligned crops.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW and OuluVS2 (public) | Public read-speech or broadcast lip-reading corpora | – | standard |
| M02 Training-only supervision | Word labels | Word classes | – | standard |
| M03 Training and adaptation | Pre-trained lip reader of Ma et al., fine-tuned on frontalized clips | Training on the target corpus with the pipeline's own alignment | – | standard |
| M04 Use-time action | Voiced speech, video only | Voiced speech video | – | standard |
| M05 Sensors | One RGB camera; frontalized face, then mouth crop | Single camera, face or mouth crop | – | standard |
| M06 Processing and decoding | Robust 3D landmark fit to a deformable face model, warp to frontal (published by the same group in 2020) | Single-camera deep lip readers: landmark alignment to a reference face, no 3D warp (5) | – | standard |
| M07 Lexicon and LM | None (word classification) | None for word classification | – | not applicable |
| M08 Output | 500 word classes (100 in Appendix F.1) | 500 LRW word classes | – | standard |
| M09 Confirmation | None | None in offline benchmarks | – | not applicable |
| M10 Correction | None | None in offline benchmarks | – | not applicable |
| M11 Reference construction | Word labels; synchronized frontal camera as ZNCC reference | Corpus transcripts or labels | – | standard |
| M12 Evaluation | Accuracy on 20 of 50 LRW test clips per word; one run per cell | Top-1 accuracy on the full LRW test set | [[3]](#ref-3) 93.2% LRW top-1, full test set, no word boundaries, mean of three seeds (2024) | not reported |
| M13 Device and cost | Per-frame iterative fit; runtime not given | Not reported in most lip-reading studies | – | not reported |

## Where the claims outrun the evidence

- **Wrong baseline for the improvement.** In Table 3 the frontalizer beats only the face-recognition frontalizers (20 to 66%), not the alignment the lip reader was trained with (82 vs 87; 85 vs 88).
- **The one gain is not attributable to frontalization.** Sec. 4 reports "an increase in performance when our frontalization method is used to fine tune the model", but the only cell above 87 is the fine-tuned model tested with the original alignment, a rise "from 87 to 88" in the [later] extension [[9]](#ref-9): 1 point on 10,000 test clips under the Sec. 4 protocol, from one run<!--calc-->. With no fine-tuning control on aligned clips, extra training explains it as well as frontalization does.
- **Two protocols, one table.** Sec. 4 describes 500 words with 200 training clips per word; Appendix F.1 describes 100 randomly chosen words with 150 and a 100-way output layer. Under F.1 the fine-tuned row would be a 100-way classifier against a 500-way pre-trained row, so the row-to-row gains compare different class counts. Both test on 20 of the 50 test clips per word, not the LRW benchmark.
- **The image benchmark avoids the hard views.** ZNCC is computed only for the 30-degree camera; 45, 60 and 90 degrees are set aside as "hardly exploited for lip reading" (Sec. 4), although a computer lip reader has been found best on a non-frontal view [[12]](#ref-12). In Table 2 the method trails at least one competitor for 4 of 9 participants<!--calc-->. The authors call the lip-reading experiments preliminary (Sec. 5).

## What the field needs next

- M06: train the same lip reader on frontalized and on aligned clips with equal steps and several seeds; test on the full LRW test set and on a large-pose test such as Cheng et al.'s [[11]](#ref-11).
- M06 and M11: report recognition on frontalized OuluVS2 views from 30 to 90 degrees, against per-view models.
- M13: give the per-frame cost of the fit and the warp.

## Questions for the authors

- Which protocol produced Table 3, 500 words or 100 words, and which 20 test clips per word were used?
- Was the lip reader also fine-tuned for the same stages on clips with its original alignment, and what did it score?

## Appendix: literature search

Target first public 2021-08 (HAL v1, 25 August 2021; ICCVW, October 2021); numbers are those of the ICCVW version. Prior means first public before 2021-02-25; [concurrent] 2021-02-25 to 2022-02-25; [later] after.

- M06, lip-reading-head-pose-normalization. Inclusion rule: camera-input speech-content recognisers (lip reading, audio-visual speech recognition, visual keyword spotting) that report a recognition result, from one filtered population: title-merged records naming a camera modality with a head-pose term, plus a whole-collection keyword search of the main text (frontalization, pose-invariant, pose normalization, view-invariant, non-frontal view or face, 3DMM, morphable model), plus every decoder the target cites, plus four recognisers absent from the collection (Koumparoulis and Potamianos 2018, GAN frontalization of mouth crops, as described by [[11]](#ref-11); [[12]](#ref-12); Rekik et al. 2014 and 2016, RGB-D lip readers, design not classified); separation, enhancement, synthesis, speaker identity, emotion, perception and non-camera studies excluded; versions merged. The same group's 2020 frontalization preprint [[4]](#ref-4) has no recogniser and is excluded from the count. Counts: slot-filled 7,345 unique studies; keyword matches 69 unique studies in the records plus 99 main-text-only matches; 192 records decided, 85 unique studies excluded. Prior recognisers: 38 unique, 20 classified by design (confirmed): landmark alignment or affine registration to a reference face, no 3D warp 5 ([[6]](#ref-6), [[2]](#ref-2), Ma et al. densely connected TCN, [[7]](#ref-7), [[8]](#ref-8)); per-view or multi-view models or inputs 5; linear mapping of non-frontal images or features to another view 5 (Lucey et al. 2007, 2007 and 2008, [[5]](#ref-5), [[12]](#ref-12)); 3D face model for training-pose augmentation only 1 ([[11]](#ref-11)); GAN frontalization of mouth crops 1; landmark-based frontalization of mouth crops 1 ([[10]](#ref-10)); head-mounted camera 1; no tight registration 1 ([[13]](#ref-13)); 3D-face-model frontalization of the image at test 0. Among the 7 classified single-camera deep recognisers, reference-face alignment is the design of 5. The other 18 name pose only as a data property or in related work, or lack source text. [concurrent] 7 and [later] 26 unique studies, not counted. Known-item recall of the keyword search against the decoders the target cites that are in the collection: 2 of 6 (0.33); the four missed name no head-pose term and were added as cited decoders. Deciding priors read: [[11]](#ref-11), [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7), [[10]](#ref-10), [[8]](#ref-8), [[13]](#ref-13), [[5]](#ref-5); [[4]](#ref-4) and [[12]](#ref-12) at the abstract; state of the art: [[3]](#ref-3); replication: [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kang, Z., Horaud, R., Sadeghi, M. “Robust Face Frontalization For Visual Speech Recognition.” *Proc. IEEE/CVF International Conference on Computer Vision Workshops (ICCVW)*, 2021, 2485-2495. doi:[10.1109/ICCVW54120.2021.00281](https://doi.org/10.1109/ICCVW54120.2021.00281). Numbers are those of the ICCVW version (HAL v3, 2021-11-08); HAL v1 deposited 2021-08-25. [wiki: hal-3326002-frontal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/hal-3326002-frontal/article.md)
2. <a id="ref-2"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *Proc. IEEE ICASSP 2021*, 2021. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). Prior; the lip reader the target fine-tunes ([33] in the target). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-practical-lipreading-with-distilled-and-efficient-models) [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)
3. <a id="ref-3"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024. arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md) [wiki: isca-ahn24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24-syncvsr/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md)
4. <a id="ref-4"></a>Kang, Z., Sadeghi, M., Horaud, R. “Face Frontalization Based on Robustly Fitting a Deformable Shape Model to 3D Landmarks.” *arXiv preprint*, 2020. arXiv:[2010.13676](https://arxiv.org/abs/2010.13676). Same-group prior; not cited by the target.
5. <a id="ref-5"></a>Estellers, V., Thiran, J. “Multipose Audio-Visual Speech Recognition.” *Proc. European Signal Processing Conference (EUSIPCO 2011)*, 2011. doi:[10.5281/zenodo.42298](https://doi.org/10.5281/zenodo.42298). [wiki: doi-10.5281-zenodo.42298](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5281-zenodo.42298/article.md)
6. <a id="ref-6"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading using Temporal Convolutional Networks.” *Proc. IEEE ICASSP 2020*, 2020. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
7. <a id="ref-7"></a>Zhang, Y., Yang, S., Xiao, J., Shan, S., Chen, X. “Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition.” *Proc. IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020. arXiv:[2003.03206](https://arxiv.org/abs/2003.03206). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition) [wiki: arxiv-2003.03206](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.03206/article.md)
8. <a id="ref-8"></a>Shillingford, B., Assael, Y., Hoffman, M. W., Paine, T., Hughes, C., Prabhu, U., et al. “Large-Scale Visual Speech Recognition.” *Proc. Interspeech 2019*, 2019. arXiv:[1807.05162](https://arxiv.org/abs/1807.05162). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-visual-speech-recognition) [wiki: isca-shillingford19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shillingford19_interspeech/article.md)
9. <a id="ref-9"></a>Kang, Z., Sadeghi, M., Horaud, R., Alameda-Pineda, X. “Expression-preserving face frontalization improves visually assisted speech processing.” *arXiv preprint*, 2022. arXiv:[2204.02810](https://arxiv.org/abs/2204.02810). Extension by the same group. [later] [wiki: arxiv-2204.02810](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.02810/article.md)
10. <a id="ref-10"></a>Chao, G., Chan, W., Lane, I. “Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments.” *Proc. Interspeech 2016*, 2016, 2120-2124. doi:[10.21437/Interspeech.2016-599](https://doi.org/10.21437/Interspeech.2016-599). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-targeted-audio-visual-models-for-speech-recognition-in-cocktail-party-environments) [wiki: isca-chao16-spktarget](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16-spktarget/article.md) [wiki: isca-chao16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16_interspeech/article.md)
11. <a id="ref-11"></a>Cheng, S., Ma, P., Tzimiropoulos, G., Petridis, S., Bulat, A., Shen, J., et al. “Towards Pose-Invariant Lip-Reading.” *Proc. IEEE ICASSP 2020*, 2020, 4357-4361. doi:[10.1109/ICASSP40776.2020.9054384](https://doi.org/10.1109/ICASSP40776.2020.9054384). arXiv:[1911.06095](https://arxiv.org/abs/1911.06095). [wiki: arxiv-1911.06095](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.06095/article.md) [wiki: doi-10.1109-icassp40776.2020.9054384](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp40776.2020.9054384/article.md)
12. <a id="ref-12"></a>Lan, Y., Theobald, B., Harvey, R. “View Independent Computer Lip-Reading.” *Proc. IEEE International Conference on Multimedia and Expo (ICME 2012)*, 2012. doi:[10.1109/ICME.2012.192](https://doi.org/10.1109/ICME.2012.192).
13. <a id="ref-13"></a>Chung, J. S., Zisserman, A. “Lip Reading in the Wild.” *Proc. Asian Conference on Computer Vision (ACCV 2016)*, 2016, 87-103. doi:[10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-in-the-wild) [wiki: w2594690981-lrw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2594690981-lrw/article.md)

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
- [`components/M06/lip-reading-head-pose-normalization.csv`](../../components/M06/lip-reading-head-pose-normalization.csv): M06 topic "lip-reading-head-pose-normalization", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [An Effective Conversion of Visemes to Words for High-Performance Automatic Lipreading](../an-effective-conversion-of-visemes-to-words-for-high-performance-automatic-lipreading/) (2021). Its 20.4% LRS2 word error rate would beat the then-best 37.9%, but its viseme-to-word converter was trained on a five-fold split of a pool that probably included most test sentences.
- [Analysis of Visual Features for Continuous Lipreading in Spanish](../analysis-of-visual-features-for-continuous-lipreading-in-spanish/) (2021). No shared measure: 23.7% WER on Spanish TV video, but with a language model built from the 120 test sentences; open decoding exceeded 90%. The feature ranking is within the error bars.
- [Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments](../audio-visual-information-fusion-using-cross-modal-teacher-student-learning-for-voice-activity-detect/) (2021). No shared benchmark: 95.73% frame accuracy on a private car test set, 0.99 points over its own audio-only detector. Bilinear fusion and teacher-student training each add under a point.
- [Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party](../audio-visual-multi-talker-speech-recognition-in-a-cocktail-party/) (2021). With a same-conference rival, first to transcribe two overlapping talkers from every face in one encoder: 9.10% WER, half its audio-only baseline. No matched earlier result or face-order control.
- [Audio-Visual Speech Recognition is Worth 32x32x8 Voxels](../audio-visual-speech-recognition-is-worth-32x32x8-voxels/) (2021). Tubelet-transformer lip-reading front end with no prior match (decoding, Appendix), but standard: 5.3x baseline parameters, no spread; video-only gain on two test sets, AV gain absent.
- [Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries](../lip-reading-with-hierarchical-pyramidal-convolution-and-self-attention/) (2021). New LRW best over prior work in 2020 (86.83% vs 85.3%), already behind concurrent systems; the multi-scale front end carries the gain, while the attention pooling repeats earlier frame weighting.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

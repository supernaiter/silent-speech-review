# A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms

Toni Heidenreich, Michael W. Spratling. arXiv preprint, 2016. [arXiv:1609.01932](https://arxiv.org/abs/1609.01932)

## Verdict

On visual-only VidTimit viseme recognition with unseen test speakers and no language model, the headline 39.4% accuracy [[1]](#ref-1) is level with the best earlier result, the 37-38% the paper reads off a figure of Cappelletta and Harte [[2]](#ref-2) (Table 8); no later VidTimit result exists (Appendix), and on TCD-TIMIT, another TIMIT-sentence corpus with unseen talkers and no language model, a [later] eigenlip HMM reaches 44.61% viseme accuracy with a 12-viseme map [[3]](#ref-3), about 5 points higher across corpus and viseme map<!--calc-->. The changed component, a 3D-DCT over every hypothesised sub-sequence joined by an HMM (M06), is new but standard: none of the 138 earlier lip-reading decoders does this (Appendix), yet it is shown once, on one split, and never against 2D inside its own pipeline (Secs. 4-5); its per-segment recipe is Picard et al.'s [[4]](#ref-4). Its evaluation (M12) is behind: the claim that 3D beats 2D "under the same test conditions" (Sec. 6) rests on other papers' numbers from other test speakers, while earlier feature comparisons ran in one recognizer on one split [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6). What holds is the paired bi-viseme gain, 37.2% to 39.4%.

## Against the field, component by component

### M06 Processing: 3D-DCT features over every hypothesised sub-sequence

**Usual approach:** Continuous lip-readers compute features per frame and add context by derivatives or by stacking neighbouring frames before a linear projection; at least 7 of the 138 earlier decoders stack frames, e.g. [[7]](#ref-7), [[5]](#ref-5). Spatiotemporal features were used only where unit boundaries were known: 3 of the 138 apply them to pre-segmented units [[8]](#ref-8), [[4]](#ref-4), [[9]](#ref-9), and one segmental recognizer took its segments from the audio [[10]](#ref-10) (Appendix). The paper departs by scoring every sub-sequence from 40 ms to a cross-validated maximum (Secs. 3.2, 4.4).

**State of the art:** On the nearest later task with no language model, a frame-level eigenlip HMM (2017) reaches 44.61% viseme accuracy on TCD-TIMIT with 17 unseen talkers [[3]](#ref-3), against 39.4% here on another corpus and viseme map; its 31.10% phoneme accuracy uses a lexicon and word bigram language model. [Concurrent] LipNet applied spatiotemporal convolutions to whole sentences with no segment search [[11]](#ref-11), the route later lip-readers took.

The segment feature is borrowed: Picard et al. already interpolated each segment to a fixed length, added the length as a feature and classified with an SVM [[4]](#ref-4), a work the paper cites (Sec. 2.4). New is the exhaustive search over start points and durations, which costs 74.2% of the run time (Table 4), as the authors concede (Sec. 6). No run replaces the 3D-DCT with a per-frame 2D-DCT inside the same pipeline (Secs. 4-5), so the gain credited to the third dimension is not measured. Verdict: standard. The claim to be first with 3D features in continuous recognition (Abstract) holds against the 138 earlier decoders (Appendix), but a new design shown once, with its 3D contribution never measured against 2D in its own pipeline, does not earn ahead.

### M12 Evaluation: 3D against 2D across papers

**Usual approach:** Feature comparisons in lip-reading run in one recognizer on one split: DCT, PCA and optical flow on VidTimit with disjoint speakers [[2]](#ref-2), 2D-DCT against AAM on one 12-speaker corpus [[5]](#ref-5), scattering against DCT on one corpus [[6]](#ref-6) (all 3 checked of the 138; 30 more candidates unclassified, Appendix).

**State of the art:** The [later] TCD-TIMIT study (2017) keeps that design, with DCT at 42.48% and eigenlips at 44.61% viseme accuracy, no language model, on one speaker-independent split [[3]](#ref-3).

The paper instead sets its numbers beside other papers' values (Tables 6 and 8) and concludes that 3D improves on 2D (Sec. 5.2); three things undo that. It says Cappelletta and Harte tested on videos drawn across all persons (Sec. 4.1), but their paper states that training and test speakers did not overlap and balances its 113 test sentences by gender [[2]](#ref-2); the test speakers still differ: the paper's eight test IDs all carry the corpus's female prefix, which suggests an all-female test set against their gender-balanced one. The 37.5% it tests against is, as the authors concede, estimated from graphs (Sec. 5.3), yet the t-test treats it as exact (p = 0.0078). And the leads, 1.5 points for phonemes and 1.9 for visemes, come from one split with no repeated runs<!--calc-->. Verdict: behind, against the best comparable work, Cappelletta and Harte on the same corpus, viseme map and measure.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | VidTimit: 43 speakers reading TIMIT sentences | Read sentences from a recorded corpus | – | standard |
| M02 Training-only supervision | Phoneme timing by audio forced alignment | Audio forced alignment | – | standard |
| M03 Training and adaptation | One SVM per unit; parameters chosen on held-out training samples | Per-unit classifiers or HMMs tuned on held-out data | – | standard |
| M04 Use-time action | Voiced speech | Voiced speech | – | standard |
| M05 Sensors | Frontal camera, 25 frames/s, normalised mouth region | Frontal mouth-region video | – | standard |
| M06 Processing and decoding | 3D-DCT over every sub-sequence, SVM scores joined by an HMM | Frame-wise features with deltas or stacked frames, HMM (7) | – | standard |
| M07 Lexicon and LM | No language model | No language model in unit-accuracy studies | – | standard |
| M08 Output | Phonemes or Jeffers visemes, with biphones or bi-visemes | Phoneme or viseme units | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | 8 test persons, 35 for training; one split | One fixed split | – | standard |
| M12 Evaluation | 3D against 2D only across papers with other test speakers | Feature types compared in one recognizer on one split (3 checked, 30 unclassified) (3) | – | behind |
| M13 Device and cost | Run time per step reported; 3D-DCT 74.2% | Compute cost reported or omitted | – | standard |

## Where the claims outrun the evidence

- The biphone gain for phonemes is marginal by the authors' own test (p = 0.0571); the bi-viseme gain (p = 0.0072) is the one that stands (Sec. 5.3).
- A 25-frame maximum is given as 250 ms (Sec. 4.4) for video at 25 frames per second (Sec. 3.1), implying an unstated resampling<!--calc-->.

## What the field needs next

- M06: the same sub-sequence, SVM and HMM pipeline with per-frame 2D-DCT and with 3D-DCT features on one split.
- M12: a rerun on Cappelletta and Harte's speaker-disjoint split or the TCD-TIMIT speaker-independent split, with several training runs.

## Questions for the authors

- What are the genders of the eight test persons, and how were they chosen?
- Which split did Ramage use for the 18.6% in Table 6?

## Appendix: literature search

Population for both topics: lip-reading decoders whose study record names optical-camera input and lip reading, VSR or AVSR, or whose title names a lip-reading term (7,345 slot-filled unique studies; 975 unique keyword matches of the record pattern), versions merged by title, non-decoders removed by a checked list and a recognizer-term filter. Dated against arXiv v1 (2016-09): prior before 2016-03, [concurrent] 2016-03 to 2017-03, [later] after 2017-03. Result: 138 prior, 24 [concurrent], 683 [later], 4 date unresolved. Ten decoders the paper cites that are outside the collection are labelled from the paper's own description and counted separately.

**M06, continuous-lipreading-segment-spatiotemporal-features.** Inclusion rule: each of the 138 prior decoders labelled by how temporal context enters its visual features: a spatiotemporal transform over hypothesised segments inside continuous decoding (the paper's design); spatiotemporal or segment-level features on pre-segmented units; segment-level features on segments fixed by the audio; frame-level features stacked over neighbouring frames. Main-text keyword matches, all checked: 6 of 138 for spatiotemporal feature terms, 20 of 138 for segment or frame-stacking terms. Checked designs: 0 of 138 with the paper's design; 3 on pre-segmented units [[8]](#ref-8), [[4]](#ref-4), [[9]](#ref-9); 1 on audio segments [[10]](#ref-10); 7 stacking neighbouring frames (confirmed, a lower bound), e.g. [[7]](#ref-7), [[5]](#ref-5); 4 naming spatiotemporal features in related work only. Of the ten cited decoders outside the collection, three apply spatiotemporal features to pre-segmented words or phrases (Sec. 2.4), one uses 2D-DCT frames (Table 6), six are unclassified. [Concurrent] continuous lip-readers with spatiotemporal features are excluded from the counts, among them [[11]](#ref-11). Recall sample: 30 random keyword matches over the whole collection, none a prior lip-reading decoder with the design. Known-item recall: 3 of 3. Later results: 8 [later] or [concurrent] decoders name VidTimit; none reports phoneme or viseme accuracy on it. State of the art: [[3]](#ref-3).

**M12, lipreading-feature-comparison-protocol.** Inclusion rule: the same 138 prior decoders, labelled by whether their own experiment compares two or more visual feature types inside one recognizer on one split; comparisons against other papers' numbers do not count. Keyword matches for a feature comparison: 33 of 138 (upper bound, related-work mentions included); checked same-split comparisons: 3 [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6); the other 30 matches are unclassified. State of the art: [[3]](#ref-3).

Papers read in full besides the target: [[2]](#ref-2), [[4]](#ref-4), [[8]](#ref-8), [[7]](#ref-7), [[5]](#ref-5), [[6]](#ref-6), [[3]](#ref-3), [[11]](#ref-11); [[9]](#ref-9) and [[10]](#ref-10) read at the matching passage.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Heidenreich, T., Spratling, M. W. “A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms.” *arXiv preprint*, 2016. arXiv:[1609.01932](https://arxiv.org/abs/1609.01932). Target. [wiki: arxiv-1609.01932](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1609.01932/article.md)
2. <a id="ref-2"></a>Cappelletta, L., Harte, N. “Phoneme-to-viseme mapping for visual speech recognition.” *International Conference on Pattern Recognition Applications and Methods (ICPRAM 2012)*, 2012, 322–329. doi:[10.5220/0003731903220329](https://doi.org/10.5220/0003731903220329). Prior; VidTimit, speaker-disjoint split, DCT, PCA and optical flow compared, Jeffers visemes. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/phoneme-to-viseme-mapping-for-visual-speech-recognition) [wiki: doi-10.5220-0003731903220329](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003731903220329/article.md)
3. <a id="ref-3"></a>Thangthai, K., Bear, H. L., Harvey, R. “Comparing phonemes and visemes with DNN-based lipreading.” *British Machine Vision Conference (BMVC 2017), Deep Learning for Machine Lip Reading workshop*, 2017. arXiv:[1805.02924](https://arxiv.org/abs/1805.02924). TCD-TIMIT speaker-independent phoneme and viseme accuracy. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/comparing-phonemes-and-visemes-with-dnn-based-lipreading) [wiki: arxiv-1805.02924](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.02924/article.md)
4. <a id="ref-4"></a>Picard, S., Ananthakrishnan, G., Wik, P., Engwall, O., Abdou, S. “Detection of specific mispronunciations using audiovisual features.” *International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/picard10_avsp.html> Prior; 3D-DCT on force-aligned phoneme segments, SVM. [wiki: isca-picard10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-picard10_avsp/article.md)
5. <a id="ref-5"></a>Lan, Y., Theobald, B., Harvey, R., Ong, E., Bowden, R. “Improving visual features for lip-reading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/lan10_avsp.html> Prior; 2D-DCT and AAM compared on one corpus; HiLDA. [wiki: isca-lan10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan10_avsp/article.md)
6. <a id="ref-6"></a>Marcheret, E., Potamianos, G., Vopicka, J., Goel, V. “Scattering vs. discrete cosine transform features in visual speech processing.” *Joint Conference on Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015. <https://www.isca-archive.org/avsp_2015/marcheret15_avsp.html> Prior; scattering and DCT features compared on one corpus. [wiki: isca-marcheret15_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-marcheret15_avsp/article.md)
7. <a id="ref-7"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-vocabulary audio-visual speech recognition by machines and humans.” *Eurospeech 2001*, 2001. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). Prior; stacked consecutive visual frames with linear projection. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans) [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
8. <a id="ref-8"></a>Pachoud, S., Gong, S., Cavallaro, A. “Space-time audio-visual speech recognition with multiple multi-class probabilistic Support Vector Machines.” *International Conference on Auditory-Visual Speech Processing (AVSP 2009)*, 2009. <https://www.isca-archive.org/avsp_2009/pachoud09_avsp.html> Prior; 2D + time SIFT on CUAVE digits. [wiki: isca-pachoud09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-pachoud09_avsp/article.md)
9. <a id="ref-9"></a>Scanlon, P., Reilly, R., de Chazal, P. “Visual feature analysis for automatic speechreading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/scanlon03_avsp.html> Prior; utterance-relative temporal features, isolated words. [wiki: isca-scanlon03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scanlon03_avsp/article.md)
10. <a id="ref-10"></a>André-Obrecht, R., Jacob, B., Parlangeau, N. “Audio visual speech recognition and segmental master slave HMM.” *International Conference on Auditory-Visual Speech Processing (AVSP 1997)*, 1997. <https://www.isca-archive.org/avsp_1997/andreobrecht97_avsp.html> Prior; labial features per acoustic segment, spelled letters. [wiki: isca-andreobrecht97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-andreobrecht97_avsp/article.md)
11. <a id="ref-11"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-end sentence-level lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Spatiotemporal convolutions over whole GRID sentences. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)

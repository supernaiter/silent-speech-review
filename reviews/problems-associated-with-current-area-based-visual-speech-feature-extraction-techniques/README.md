# Problems associated with current area-based visual speech feature extraction techniques

Patrick Lucey, David Dean, Sridha Sridharan. Proc. AVSP 2005, British Columbia, 2005. [ISCA Archive](https://www.isca-archive.org/avsp_2005/lucey05_avsp.html)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read isolated digits, 36 CUAVE speakers, five repetitions each | Read speech |  | ● Standard (About half an hour of visual data, as the authors note.) |
| M02 Teacher signal | Digit labels | Class labels |  | ● Standard (No auxiliary supervision.) |
| M03 Train / calibrate | Pooled training; per-speaker MLLR for the adapted models | Pooled multi-speaker training |  | ● Standard (Adaptation data not stated; test speakers are in training.) |
| M04 Use-time act | Offline isolated words | Offline recognition |  | ● Standard (Use-time action matches training.) |
| M05 Sensing | Frontal video; colour-threshold face, eye and lip location; 30x18 mouth region | Mouth region of frontal video |  | ● Standard (Skin thresholds from hand-picked points per speaker; position error not measured.) |
| M06 Decoding | PCA or DCT, 20 coefficients plus deltas, with or without the sequence-mean image; 3-state word HMMs | Appearance features, of 45 | 29 of 45 | ● Standard (Mean removal already in 8 of 29 earlier appearance-feature decoders; no LDA; free-parts proposed without a system.) |
| M07 Runtime aids | Ten-word closed vocabulary, no language model | Closed vocabulary |  | ● Standard (Isolated digits.) |
| M08 Output | One of ten digit words | Word labels |  | ● Standard (No sub-word units.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | CUAVE prompts | Prompted transcripts |  | ● Standard (Corpus labels.) |
| M12 Evaluation | One partition, fifth repetition tested, test speakers in training; WER only | Fixed partition, one figure per system |  | ● Standard (Non-adapted models labelled speaker independent although test speakers are in training; no repeated partitions.) |
| M13 Hardware & limits | Not reported | Not reported |  | ✕ Not reported (No compute or latency figures; DCT preferred for cost without a measurement.) |

</details>

## Verdict

On the authors' own CUAVE partition (36 speakers, four repetitions per speaker for training, the fifth for testing), mean-removed DCT gave 42.74% visual-only word error without adaptation and 21.03% with per-speaker MLLR [[1]](#ref-1). The partition is the paper's own (Sec. 4), but an earlier speaker-independent CUAVE result, 53.3% accuracy (Gowdy et al. 2004, as reported by [[2]](#ref-2)), already exceeds this paper's 57.26% on seen speakers<!--calc-->; today held-out-speaker CUAVE reaches 83% (17% error<!--calc-->) [[3]](#ref-3), and per-speaker models on the same within-speaker split reach 81.03% [[4]](#ref-4). The one changed component, the visual front end, is standard: 8 of 29 earlier appearance-feature decoders, all from IBM or IBM-led work, already removed the per-utterance feature mean (Appendix) [[5]](#ref-5), as the authors acknowledge (Sec. 2). The front-end diagnosis is not new either: a 3-pixel shift had cut word accuracy from 100% to 68% [[6]](#ref-6), and training on shifted crops had raised held-out-speaker digit accuracy from 60.3% to 74.5% [[7]](#ref-7), while this paper measures no position error. The strongest overreach is a label: Table 1 calls the non-adapted models speaker independent although every test speaker supplies four training repetitions (Sec. 4), so the case against adaptation for an unseen kiosk user (Sec. 5) rests on an untested condition. The free-parts remedy has no result here or in the [concurrent] companion abstract [[8]](#ref-8).

## Against the field, component by component

### M06 Processing: appearance features, mean removal and mouth-region position

**Usual approach:** Of 45 earlier lip-reading decoders (Appendix), 29 used appearance features from mouth-region pixels and 16 shape or contour parameters only; 8 of the 29, all IBM or IBM-led pipelines, subtracted the per-utterance feature mean, and 2 more the per-utterance mean intensity. The paper departs only by comparing PCA and DCT, 20 coefficients plus deltas, with and without the sequence-mean image, and by leaving out LDA.

**State of the art:** Before the paper, the best speaker-independent CUAVE visual accuracy was 53.3% (2004), as reported by [[2]](#ref-2), and the nearest appearance-feature digit result with held-out speakers was 74.5% on M2VTS over 37 leave-one-speaker-out runs (2000) [[7]](#ref-7). Today held-out-speaker CUAVE reaches 83% word accuracy with visemic AAM features against 71% for PCA, six speakers held out per fold (2009) [[3]](#ref-3); on this paper's own within-speaker split, per-speaker models reach 81.03% over 33 speakers (2015) [[4]](#ref-4), against 57.26% here without adaptation and 78.97% with it<!--calc-->.

Mean removal lowers WER by 6.92 points for DCT (13.9% relative) and 8.33 points for PCA (15.9% relative)<!--calc-->, close to the 15.9% error reduction that per-utterance intensity subtraction gave on M2VTS digits [[7]](#ref-7)<!--calc-->. For DCT the step equals IBM's coefficient-level normalisation over the sequence [[5]](#ref-5): the transform is linear<!--calc-->.

The authors concede that their tracker let the region drift (Sec. 5) but report neither the drift nor its effect on WER. Heckmann et al., whom the paper cites as DCT work (Sec. 1) but not for this test, had shifted the DCT input region by 6 and 11 pixels [[9]](#ref-9); 2 of 29 earlier appearance-feature decoders reported such a test and 1 trained against it (Appendix).

The free-parts proposal has no system behind it. In the group's 2008 patch study the best patch alone was weaker than the whole region, and fused with it gave 26.76% against 27.66% WER [[10]](#ref-10); a 2006 fused holistic and patch system is listed at 77.08% on CUAVE [[11]](#ref-11). The proposal was partly borne out, as a complement. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read isolated digits, 36 CUAVE speakers, five repetitions each | Read speech | – | standard |
| M02 Training-only supervision | Digit labels | Class labels | – | standard |
| M03 Training and adaptation | Pooled training; per-speaker MLLR for the adapted models | Pooled multi-speaker training | – | standard |
| M04 Use-time action | Offline isolated words | Offline recognition | – | standard |
| M05 Sensors | Frontal video; colour-threshold face, eye and lip location; 30x18 mouth region | Mouth region of frontal video | – | standard |
| M06 Processing and decoding | PCA or DCT, 20 coefficients plus deltas, with or without the sequence-mean image; 3-state word HMMs | Appearance features, of 45 (29) | – | standard |
| M07 Lexicon and LM | Ten-word closed vocabulary, no language model | Closed vocabulary | – | standard |
| M08 Output | One of ten digit words | Word labels | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | CUAVE prompts | Prompted transcripts | – | standard |
| M12 Evaluation | One partition, fifth repetition tested, test speakers in training; WER only | Fixed partition, one figure per system | – | standard |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- **"Speaker independent" models.** Table 1 calls the non-adapted models speaker independent, yet each speaker gives four repetitions to training and one to testing (Sec. 4).
- **The best area feature is left out.** Section 1 calls LDA with MLLT and mean subtraction the best mouth feature set to date; Section 2 tests only PCA and DCT. The verdict on area-based features (Sec. 7) is drawn without it.
- **Speaker dominance shown on two speakers.** Fig. 3 plots two DCT coefficients for two speakers and three digits; the statement that this holds for all speakers and digits (Sec. 5) carries no measure.
- **Deltas credited without a control.** Deltas are appended in every condition (Sec. 2), yet Sec. 5 credits them with part of the mean-removal gain.
- **"Over 20%" from adaptation (Sec. 5).** Table 1 gives gains of 14.70 (PCA), 19.73 (MRPCA), 23.74 (DCT) and 21.71 (MRDCT) points<!--calc-->: over 20 points for two of four features, over 20% relative for all four<!--calc-->.
- **Parity with other work (Sec. 5).** The paper places its results at the level of the IBM and Heckmann work it cites, both on other corpora; on CUAVE, an earlier unseen-speaker result was already above its seen-speaker accuracy [[2]](#ref-2).

## What the field needs next

- M06: WER against a controlled shift of the mouth region on the same CUAVE data, for holistic and patch features.
- M12: leave-one-speaker-out over the 36 speakers, so non-adapted results are speaker independent and adaptation is measured on unseen speakers.
- M06: the comparison repeated with LDA and MLLT over stacked frames, the feature set the paper itself ranks best.

## Questions for the authors

- Which repetition was held out for each speaker?
- Did MLLR adapt on the test speaker's four training repetitions?
- How far, in pixels, did the tracked region move, and in how many test utterances?
- Why was LDA with MLLT left out, given Section 1?

## Appendix: literature search

**M06, appearance feature mean removal and ROI shift.** Inclusion rule: visual-only or audio-visual speech recognizers of one filtered lip-reading decoder population (optical-camera input and a lip-reading, VSR or AVSR term in the study record, or such a term in the title), versions merged by real title, non-decoders removed; every prior decoder labelled from its own method sections by its visual features (appearance features from mouth-region pixels, or shape and contour parameters only), by per-utterance mean removal of features or image intensity, and by any test or training procedure for mouth-region position errors. Features named only in related work do not count; shape plus appearance counts as appearance; perception, synthesis, tracking-only and corpus papers are excluded.

- Counts: 7,345 unique studies slot-filled for this component; 975 unique studies matching the lip-reading population pattern; after merging versions and removing 473 non-decoders, 45 prior, 8 [concurrent], 816 [later] and 1 date-unresolved decoders, dated against 2005-07 (prior before 2005-01, [concurrent] 2005-01 to 2006-01).
- Design labels over the 45 prior decoders: appearance features 29, shape or contour only 16; of the 29, per-utterance feature mean normalisation 8, per-utterance intensity mean subtraction 2, a reported effect of mouth-region shift 2, shift compensation in training 1.
- Usual design for the table: appearance features, 29 of 45, confirmed design labels (unique studies).
- Works the target cites that are not in the collection (Potamianos et al. 1998; Bregler and Konig 1994; Potamianos and Neti 2001; Patterson and Gowdy 2003; Motlicek et al. 2004; S. Lucey 2003; Patterson et al. 2002) are excluded from the count.
- Read in full at the deciding passages: [[6]](#ref-6), [[9]](#ref-9), [[7]](#ref-7), [[5]](#ref-5) (prior); [[8]](#ref-8) ([concurrent]); [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2), [[11]](#ref-11), [[12]](#ref-12), [[13]](#ref-13), [[10]](#ref-10) ([later]); Gowdy et al. 2004 and Benhaim et al. 2013 are taken from the listing in [[2]](#ref-2).
- Known-item recall of the topic pattern: 0.83 (5 of 6 seeds); the missed seed [[9]](#ref-9) is in the population through its title.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lucey, P., Dean, D., Sridharan, S. “Problems associated with current area-based visual speech feature extraction techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005, 73-78. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> Target. [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
2. <a id="ref-2"></a>Tao, F., Busso, C. “Lipreading approach for isolated digits recognition under whisper and neutral speech.” *Proc. Interspeech 2014*, 2014, 1154-1158. doi:[10.21437/Interspeech.2014-294](https://doi.org/10.21437/Interspeech.2014-294). Later; reports earlier CUAVE speaker-independent figures (Gowdy et al. 2004, 53.3%; Benhaim et al. 2013, 85%). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-approach-for-isolated-digits-recognition-under-whisper-and-neutral-speech) [wiki: isca-tao14-digitlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tao14-digitlip/article.md) [wiki: isca-tao14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tao14_interspeech/article.md)
3. <a id="ref-3"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Adaptive multimodal fusion by uncertainty compensation with application to audiovisual speech recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2009, 17(3), 423-435. doi:[10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515). Later; CUAVE visual-only isolated digits, 30 training and 6 held-out speakers rotated over six groups. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn) [wiki: doi-10.1109-tasl.2008.2011515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tasl.2008.2011515/article.md)
4. <a id="ref-4"></a>Kumaravel, S. S. “Visual speech recognition using histogram of oriented displacements.” *MS thesis, Clemson University*, 2015. <https://tigerprints.clemson.edu/all_theses/2112/> Later; CUAVE normal digits, per-speaker models, four repetitions for training and one for testing, five folds. [later] [wiki: oa-W650851844](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W650851844/article.md)
5. <a id="ref-5"></a>Potamianos, G., Neti, C. “Stream confidence estimation for audio-visual speech recognition.” *Proc. International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; DCT visual features with feature mean normalisation over the sequence. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
6. <a id="ref-6"></a>Meier, U., Stiefelhagen, R., Yang, J. “Preprocessing of visual speech under real world conditions.” *Proc. Auditory-Visual Speech Processing (AVSP 1997)*, 1997. <https://www.isca-archive.org/avsp_1997/meier97_avsp.html> Prior; reports the effect of a 3-pixel image shift on a pixel-based lip reader. [wiki: isca-meier97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meier97_avsp/article.md)
7. <a id="ref-7"></a>Vanegas, O., Tokuda, K., Kitamura, T. “Lip location normalized training for visual speech recognition.” *IEICE Transactions on Information and Systems*, 2000, E83-D(11), 1969-1977. <https://search.ieice.org/bin/summary.php?id=e83-d_11_1969> Prior; per-utterance intensity normalisation and shifted-crop training, M2VTS digits, 37 held-out speakers. Not cited by the target. [wiki: w1502046690-nitech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w1502046690-nitech/article.md)
8. <a id="ref-8"></a>Lucey, S., Lucey, P. “Improved speech reading through a free-parts representation.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05b_avsp.html> Concurrent; same conference, abstract and references only. [concurrent] [wiki: isca-lucey05b_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05b_avsp/article.md)
9. <a id="ref-9"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Effects of image distortions on audio-visual speech recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 2003)*, 2003, 163-168. <https://www.isca-archive.org/avsp_2003/heckmann03_avsp.html> Prior; cited by the target as [11]; tests a shifted mouth region with DCT features. [wiki: isca-heckmann03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann03_avsp/article.md)
10. <a id="ref-10"></a>Lucey, P., Potamianos, G., Sridharan, S. “Patch-based analysis of visual speech from multiple views.” *Proc. Auditory-Visual Speech Processing (AVSP 2008)*, 2008. <https://www.isca-archive.org/avsp_2008/lucey08_avsp.html> Later; same group, holistic against patch features on the IBM smart-room connected-digit corpus. [later] [wiki: isca-lucey08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_avsp/article.md)
11. <a id="ref-11"></a>Ngiam, J., Khosla, A., Kim, M., Nam, J., Lee, H., Ng, A. Y. “Multimodal deep learning.” *Proc. International Conference on Machine Learning (ICML 2011)*, 2011. <https://ai.stanford.edu/~ang/papers/icml11-MultimodalDeepLearning.pdf> Later; Table 1b lists CUAVE video results, including Lucey and Sridharan 2006, fused holistic and patch features. [later] [wiki: w2076462394-ngiamavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2076462394-ngiamavsr/article.md)
12. <a id="ref-12"></a>Wu, G., Zhu, J. “An extension 2DPCA based visual feature extraction method for audio-visual speech recognition.” *Proc. Interspeech 2007*, 2007. doi:[10.21437/Interspeech.2007-297](https://doi.org/10.21437/Interspeech.2007-297). Later; CUAVE visual-only word accuracy with 24 training and 12 held-out speakers (Table 1). [later] [wiki: isca-wu07d_2dpca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu07d_2dpca/article.md) [wiki: isca-wu07d-2dpca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu07d-2dpca/article.md) [wiki: isca-wu07d_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu07d_interspeech/article.md)
13. <a id="ref-13"></a>Lucey, P., Sridharan, S., Dean, D. “Continuous pose-invariant lipreading.” *Proc. Interspeech 2008*, 2008, 2679-2682. doi:[10.21437/Interspeech.2008-664](https://doi.org/10.21437/Interspeech.2008-664). Later; same group, CUAVE normal task with 25 training and 8 test speakers per partition. [later] [wiki: isca-lucey08_poselip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_poselip/article.md) [wiki: isca-lucey08-poseinv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08-poseinv/article.md) [wiki: isca-lucey08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_interspeech/article.md)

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
- [`components/M06/appearance-feature-mean-removal-and-roi-shift.csv`](../../components/M06/appearance-feature-mean-removal-and-roi-shift.csv): M06 topic "appearance-feature-mean-removal-and-roi-shift", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition](../a-new-posterior-based-audio-visual-integration-method-for-robust-speech-recognition/) (2005). No shared benchmark: tested only on the authors' ten-speaker digit set. Per-frame choice among audio, video and joint streams echoes earlier multi-stream rules; compared only with fixed weights.
- [Audio-Visual Speech Recognition with a Hybrid SVM-HMM System](../audio-visual-speech-recognition-with-a-hybrid-svm-hmm-system/) (2005). First audio-visual recognizer with SVM frame scoring; its 91% on Tulips1 at 10 dB noise trails an earlier Tulips1 system (94.8% at 6 dB), and no Gaussian-mixture baseline is run.
- [Exploiting lower face symmetry in appearance-based automatic speechreading](../exploiting-lower-face-symmetry-in-appearance-based-automatic-speechreading/) (2005). Level with the best on the 623-utterance IBM studio digit split (28.2% vs 28.56% WER); the symmetry idea predates it, and the gain is clear only up to 50 coefficients.
- [Analysis of Correlation between Audio and Visual Speech Features for Clean Audio Feature Prediction in Noise](../analysis-of-correlation-between-audio-and-visual-speech-features-for-clean-audio-feature-prediction/) (2006). No matched benchmark then or now; predicts formants from face video at about 12.3% error on one speaker with an existing mixture regression, and its broad-over-fine finding repeats Berthommier (2003).
- [Automatic Lips Reading for Audio-Visual Speech Processing and Recognition](../automatic-lips-reading-for-audio-visual-speech-processing-and-recognition/) (2004). No shared measure: 53.8% on its own 10 words with 5 unseen speakers, below 74.5% for an earlier 10-digit lip reader on unseen speakers; its four lip height and width features explain much of the gap.
- [Lip Localization and Viseme Classification for Visual Speech Recognition](../lip-localization-and-viseme-classification-for-visual-speech-recognition-alife/) (2007). No shared measure: 72.73% on three French lip-read syllables from 33 test tokens. The dark-mouth feature credited for the result had a 2001 precedent and is never tested by removal.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

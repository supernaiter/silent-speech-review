# Problems associated with current area-based visual speech feature extraction techniques

Patrick Lucey, David Dean, Sridha Sridharan. Proc. AVSP 2005, British Columbia, 2005. [ISCA Archive](https://www.isca-archive.org/avsp_2005/lucey05_avsp.html)

## Verdict

On the authors' own CUAVE partition (36 speakers, four repetitions per speaker for training, the fifth for testing), the best feature, mean-removed DCT, gave 42.74% visual-only word error without adaptation and 21.03% with per-speaker MLLR [[1]](#ref-1); no earlier study reports this partition, and the closest later CUAVE results, on held-out speakers, are 58.21% word accuracy (2007), about 41.8% error<!--calc-->, [[2]](#ref-2) and 46.88% WER from the same group (2008) [[3]](#ref-3). The one component the paper changes, the visual front end, is standard: 8 of 29 earlier appearance-feature decoders already removed the per-utterance feature mean (Appendix), IBM's DCT front end among them [[4]](#ref-4), and the authors credit the step to Potamianos et al. (Sec. 2). Its front-end diagnosis is not new either: a 3-pixel shift had cut word accuracy from 100% to 68% [[5]](#ref-5), and training on shifted crops had raised held-out-speaker digit accuracy from 60.3% to 74.5% [[6]](#ref-6), while this paper measures no position error. The strongest overreach is a label: Table 1 calls the non-adapted models speaker independent although every test speaker supplies four training repetitions (Sec. 4), so the case against adaptation for an unseen kiosk user (Sec. 5) rests on an untested condition. The free-parts remedy has no result here or in the [concurrent] companion abstract [[7]](#ref-7), and the group's 2008 patch study found mouth patches less informative than the whole mouth region [[8]](#ref-8).

## Against the field, component by component

### M06 Processing: appearance features, mean removal and mouth-region position

**Usual approach:** Of 45 earlier lip-reading decoders (Appendix), 29 used appearance features from mouth-region pixels and 16 shape or contour parameters only; 8 of the 29 subtracted the per-utterance feature mean and 2 more the per-utterance mean intensity. The paper departs only by comparing PCA and DCT, 20 coefficients plus deltas, with and without the sequence-mean image, and by leaving out LDA.

**State of the art:** Before the paper, the nearest digit result with appearance features and held-out speakers was 74.5% on M2VTS over 37 leave-one-speaker-out runs (2000) [[6]](#ref-6). On CUAVE today the best held-out-speaker figure is 58.21% word accuracy with 12 test speakers (2007) [[2]](#ref-2); this paper's 42.74% error on seen speakers is no better than that roughly 41.8% error on unseen ones<!--calc-->.

Mean removal lowers WER by 6.92 points for DCT (13.9% relative) and 8.33 points for PCA (15.9% relative)<!--calc-->, close to the 15.9% error reduction that per-utterance intensity subtraction gave on M2VTS digits [[6]](#ref-6)<!--calc-->. For DCT the step equals IBM's coefficient-level normalisation over the sequence [[4]](#ref-4): the transform is linear, so removing the mean image before it removes the mean coefficient vector after it<!--calc-->.

The front-end argument is not measured. The authors concede that their tracker let the region drift (Sec. 5) but report neither the drift nor its effect on WER. Heckmann et al., cited by the paper only for the level of their results, had shifted the DCT input region by 6 and 11 pixels to test exactly this [[9]](#ref-9); 2 of 29 earlier appearance-feature decoders reported such a test and 1 trained against it (Appendix).

The free-parts proposal has no system behind it. When the group built patch features in 2008, the best patch fused with the whole region gave 26.76% against 27.66% WER for the whole region alone [[8]](#ref-8), and its 2008 CUAVE system kept a mean-removed holistic DCT [[3]](#ref-3). Verdict: standard.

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
- **"Over 20%" from adaptation (Sec. 5).** Table 1 gives gains of 14.70 (PCA), 19.73 (MRPCA), 23.74 (DCT) and 21.71 (MRDCT) points<!--calc-->; the claim holds for two of four features.
- **Small test set.** The authors name about half an hour of visual data as a main cause (Sec. 5); with 360 test words per condition<!--calc--> and one partition, the 6.92-point mean-removal gain is about 25 words<!--calc-->.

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
- Read in full at the deciding passages: [[5]](#ref-5), [[9]](#ref-9), [[6]](#ref-6), [[4]](#ref-4) (prior); [[7]](#ref-7) ([concurrent]); [[2]](#ref-2), [[3]](#ref-3), [[8]](#ref-8) ([later]).
- Known-item recall of the topic pattern: 0.83 (5 of 6 seeds); the missed seed [[9]](#ref-9) is in the population through its title.

## References

Numbered by first citation. BibTeX in the same order and keys: [problems-associated-with-current-area-based-visual-speech-feature-extraction-techniques.bib](problems-associated-with-current-area-based-visual-speech-feature-extraction-techniques.bib).

1. <a id="ref-1"></a>Lucey, P., Dean, D., Sridharan, S. “Problems associated with current area-based visual speech feature extraction techniques.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005, 73-78. <https://www.isca-archive.org/avsp_2005/lucey05_avsp.html> Target. [wiki: isca-lucey05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05_avsp/article.md)
2. <a id="ref-2"></a>Wu, G., Zhu, J. “An extension 2DPCA based visual feature extraction method for audio-visual speech recognition.” *Proc. Interspeech 2007*, 2007. doi:[10.21437/Interspeech.2007-297](https://doi.org/10.21437/Interspeech.2007-297). Later; CUAVE visual-only word accuracy with 24 training and 12 held-out speakers (Table 1). [later] [wiki: isca-wu07d_2dpca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu07d_2dpca/article.md) [wiki: isca-wu07d-2dpca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu07d-2dpca/article.md) [wiki: isca-wu07d_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu07d_interspeech/article.md)
3. <a id="ref-3"></a>Lucey, P., Sridharan, S., Dean, D. “Continuous pose-invariant lipreading.” *Proc. Interspeech 2008*, 2008, 2679-2682. doi:[10.21437/Interspeech.2008-664](https://doi.org/10.21437/Interspeech.2008-664). Later; same group, CUAVE normal task with 25 training and 8 test speakers per partition. [later] [wiki: isca-lucey08_poselip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_poselip/article.md) [wiki: isca-lucey08-poseinv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08-poseinv/article.md) [wiki: isca-lucey08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_interspeech/article.md)
4. <a id="ref-4"></a>Potamianos, G., Neti, C. “Stream confidence estimation for audio-visual speech recognition.” *Proc. International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; DCT visual features with feature mean normalisation over the sequence. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
5. <a id="ref-5"></a>Meier, U., Stiefelhagen, R., Yang, J. “Preprocessing of visual speech under real world conditions.” *Proc. Auditory-Visual Speech Processing (AVSP 1997)*, 1997. <https://www.isca-archive.org/avsp_1997/meier97_avsp.html> Prior; reports the effect of a 3-pixel image shift on a pixel-based lip reader. [wiki: isca-meier97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meier97_avsp/article.md)
6. <a id="ref-6"></a>Vanegas, O., Tokuda, K., Kitamura, T. “Lip location normalized training for visual speech recognition.” *IEICE Transactions on Information and Systems*, 2000, E83-D(11), 1969-1977. <https://search.ieice.org/bin/summary.php?id=e83-d_11_1969> Prior; per-utterance intensity normalisation and shifted-crop training, M2VTS digits, 37 held-out speakers. Not cited by the target. [wiki: w1502046690-nitech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w1502046690-nitech/article.md)
7. <a id="ref-7"></a>Lucey, S., Lucey, P. “Improved speech reading through a free-parts representation.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/lucey05b_avsp.html> Concurrent; same conference, abstract and references only. [concurrent] [wiki: isca-lucey05b_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey05b_avsp/article.md)
8. <a id="ref-8"></a>Lucey, P., Potamianos, G., Sridharan, S. “Patch-based analysis of visual speech from multiple views.” *Proc. Auditory-Visual Speech Processing (AVSP 2008)*, 2008. <https://www.isca-archive.org/avsp_2008/lucey08_avsp.html> Later; same group, holistic against patch features on the IBM smart-room connected-digit corpus. [later] [wiki: isca-lucey08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_avsp/article.md)
9. <a id="ref-9"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Effects of image distortions on audio-visual speech recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 2003)*, 2003, 163-168. <https://www.isca-archive.org/avsp_2003/heckmann03_avsp.html> Prior; cited by the target as [11]; tests a shifted mouth region with DCT features. [wiki: isca-heckmann03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann03_avsp/article.md)

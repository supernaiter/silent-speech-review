# Mutual Information Based Visual Feature Selection for Lipreading

Patricia Scanlon, Gerasimos Potamianos, Vit Libal, Stephen M. Chu. Interspeech 2004 (ICSLP), Jeju Island, 2004. doi:[10.21437/Interspeech.2004-423](https://doi.org/10.21437/Interspeech.2004-423)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 50 subjects reading connected-digit strings aloud in a studio | Recorded voiced speech |  | ● Standard (IBM studio digit corpus) |
| M02 Teacher signal | HMM-state labels from forced alignment of the time-synchronous audio, used to estimate the mutual information | Audio-derived alignments as labels for visual training |  | ● Standard (labels from audio forced alignment (Sec. 2.2)) |
| M03 Train / calibrate | Maximum-likelihood phone HMM training on visual features | Maximum-likelihood HMM training |  | ● Standard (as in the IBM studio front end and corpus) |
| M04 Use-time act | Voiced speech, video of the face | Voiced speech |  | ● Standard (as in the IBM studio front end and corpus) |
| M05 Sensing | Frontal studio camera, 704x480 MPEG2 video at 30 Hz | Frontal camera on the mouth region |  | ● Standard (as in the IBM studio front end and corpus) |
| M06 Decoding | DCT coefficients of a 64x64 mouth region ranked by mutual information with 66 HMM-state classes, optional pairwise joint terms, then LDA/MLLT and phone HMMs | Highest-energy DCT coefficients, of 12 earlier DCT recognizers stating a rule | 11 of 12 | ● Standard (first ranking of single DCT coefficients by mutual information; class-label LDA projection already beat unsupervised reduction at equal size (1994) and follows selection in the IBM front end; no gain at 100 coefficients) |
| M07 Runtime aids | 11-word digit vocabulary, no grammar, stack decoder | Closed small vocabulary |  | ● Standard (as in the IBM studio front end and corpus) |
| M08 Output | Digit string | Word sequence |  | ● Standard (as in the IBM studio front end and corpus) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (offline study) |
| M10 Correction | None (offline) | None |  | – Not applicable (offline study) |
| M11 Eval reference | IBM studio connected-digit corpus, 50 subjects, about 8 h training and 623 test sequences, multi-speaker | Small in-house audio-visual corpora |  | ● Standard (as in the IBM studio front end and corpus) |
| M12 Evaluation | Visual-only WER on one multi-speaker split, 1.6-point significance threshold; variant for Fig. 4 picked on the test set | WER on one split |  | ● Standard (held-out set not used) |
| M13 Hardware & limits | Cost of the mutual-information estimation not given | Not reported in this era |  | ✕ Not reported (the 2005 follow-up names the cost as a drawback) |

</details>

## Verdict

On the 623-utterance multi-speaker test set of the IBM studio digit corpus the paper was level with the best: its mutual-information (MI) front end gives 28.88% visual-only word error rate (WER) [[1]](#ref-1), against 28.56% for its own energy baseline and 29.46% for the earlier system on the same split [[2]](#ref-2), all within the 1.6 points the authors call significant (Sec. 3.2); the [later] 28.2% of the same group on that test set [[3]](#ref-3) is also within it, 0.7 points away<!--calc-->. The changed component, ranking DCT coefficients by their MI with HMM-state classes (M06), is standard: the ranking of single coefficients is new, as the authors claim (Sec. 1), but label-trained reduction had beaten unsupervised reduction at equal size in 1994 [[4]](#ref-4), the criterion came from audio feature selection (Sec. 1), and the IBM front end applies a label-trained LDA after selection [[2]](#ref-2). Its only gain, 75.69% to 59.69% WER at five coefficients, is measured with that LDA switched off, about 31 points above the operating point<!--calc-->, and a [later] test on another corpus found LDA better than MI ranking between 4 and 20 features [[5]](#ref-5).

## Against the field, component by component

### M06 Processing: choosing which DCT coefficients feed the recognizer

**Usual approach:** Of 48 classified earlier recognizers, 13 use a DCT front end; of the 12 that state the selection rule, 11 keep the highest-energy coefficients, 8 of them reports of the IBM front end this paper modifies [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), plus the first author's 2003 study [[9]](#ref-9); 1 applies PCA to all 256 [[10]](#ref-10); none ranks single coefficients by a class-label criterion (Appendix). Label-driven reduction was usual as a projection: 32 phone-trained LDA coefficients gave 53% and 52% word accuracy against 52% and 45% for 32 principal components [[4]](#ref-4), and the IBM front end projects the selected coefficients to 30 dimensions by LDA [[2]](#ref-2).

**State of the art:** On the same test set the best result is 28.2% WER (2005) with even-column energy templates [[3]](#ref-3), a [later] rule built to "mimic the mutual information based ones" and taken up later [[11]](#ref-11), [[12]](#ref-12). On CUAVE, a [later] comparison found LDA better than maximum-MI selection between 4 and 20 features [[5]](#ref-5). Later systems on the IBM corpus learn the front end and select no coefficients, at 5.07% on another partition (2017) [[13]](#ref-13).

At five coefficients MI cuts WER by 16 points absolute, 21% relative<!--calc-->; the advantage holds for both temporal schemes up to 25 coefficients and is gone above 30 (Sec. 3.3), which the authors attribute to the energy mask also holding the discriminative coefficients there. At the operating point, 100 coefficients with intra- and inter-frame LDA/MLLT, the proposed rule gives 28.88% against 28.56%, and two ablations and the averaged joint-MI variant are 1.8 to 3.7 points worse (Table 1)<!--calc-->. The evidence is one corpus and one split, and the deciding comparison, MI ranking against the label-trained projection at the same small size, is absent. Verdict: standard: the ranking of single coefficients is new (Appendix), but neither the use of class labels nor a gain at the operating point is.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 50 subjects reading connected-digit strings aloud in a studio | Recorded voiced speech | – | standard |
| M02 Training-only supervision | HMM-state labels from forced alignment of the time-synchronous audio, used to estimate the mutual information | Audio-derived alignments as labels for visual training | – | standard |
| M03 Training and adaptation | Maximum-likelihood phone HMM training on visual features | Maximum-likelihood HMM training | – | standard |
| M04 Use-time action | Voiced speech, video of the face | Voiced speech | – | standard |
| M05 Sensors | Frontal studio camera, 704x480 MPEG2 video at 30 Hz | Frontal camera on the mouth region | – | standard |
| M06 Processing and decoding | DCT coefficients of a 64x64 mouth region ranked by mutual information with 66 HMM-state classes, optional pairwise joint terms, then LDA/MLLT and phone HMMs | Highest-energy DCT coefficients, of 12 earlier DCT recognizers stating a rule (11) | 28.2% WER on the same test set, even-column energy templates [[3]](#ref-3) | standard |
| M07 Lexicon and LM | 11-word digit vocabulary, no grammar, stack decoder | Closed small vocabulary | – | standard |
| M08 Output | Digit string | Word sequence | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | IBM studio connected-digit corpus, 50 subjects, about 8 h training and 623 test sequences, multi-speaker | Small in-house audio-visual corpora | – | standard |
| M12 Evaluation | Visual-only WER on one multi-speaker split, 1.6-point significance threshold; variant for Fig. 4 picked on the test set | WER on one split | – | standard |
| M13 Device and cost | Cost of the mutual-information estimation not given | Not reported in this era | – | not reported |

## Where the claims outrun the evidence

- The abstract says the gains "diminish" at higher dimensions. For the proposed rule they vanish (28.88% against 28.56%); two ablations and the averaged joint-MI variant are 1.8 to 3.7 points worse, at or beyond the authors' approximate 1.6-point threshold (Table 1)<!--calc-->.
- The five-coefficient rows compare selection rules without the intra-frame LDA/MLLT that every operating-point system uses (Table 1 caption), so the gain is shown only where the field's own label-driven projection is switched off.
- The variant in Fig. 4 is "the best MI selection technique of the table" (Sec. 3.3), chosen on test WER, though the group's partition has a 663-utterance held-out set [[2]](#ref-2).
- Sec. 2.2 puts high MI and the energy emphasis both in the odd columns; the follow-up says MI favours the even columns and energy the odd ones [[3]](#ref-3). As printed, the two disagree on the pattern the symmetry rule came from.

## What the field needs next

- M06: on the IBM corpus, MI ranking against intra-frame LDA from the energy pool at the same output size, with the variant chosen on the held-out set.
- M06: the same comparison under the speaker-independent and office conditions of the group's corpora [[2]](#ref-2).

## Questions for the authors

- Which MI variant and dimensionality would the held-out set select, and with what test WER?
- What WER does intra-frame LDA/MLLT from the 100 energy coefficients down to five dimensions give?
- How long does MI estimation over all 4096 coefficients take on the training data?
- Are the "odd columns" of Sec. 2.2 counted from one, so that they are the even columns of the 2005 follow-up?

## Appendix: literature search


- M06, visual-dct-coefficient-selection. Inclusion rule: visual-only or audio-visual speech recognizers of the filtered lip-reading decoder population of the topic table, re-dated against 2004-10 (prior before 2004-04, [concurrent] 2004-04 to 2005-04, [later] after 2005-04), plus every decoder the target cites; each prior labelled from its own method section by visual feature family and, for DCT front ends, by the coefficient selection rule and whether it uses class labels (mutual information, Fisher ratio or other discriminant ranking of single coefficients) or not (energy, variance, low-frequency mask, PCA); LDA after an unsupervised selection counts under the selection rule; mutual information used for audio-video synchrony or stream weighting does not count; versions merged by title; target excluded. Counts: 7345 recognizers with the processing slot filled (slot-filled) and 975 with lip-reading terms (pattern match), all years; 1400 candidate rows, each given an include or exclude decision. Prior population 51: 48 classified (32 appearance, 16 shape or contour only), 3 unclassified. DCT front ends 13; selection rule stated 12 (the unstated one is Potamianos, Graf and Cosatto, ICIP 1998, outside the collection); highest energy 11 (confirmed, per-study labels), 8 of them reports of the IBM front end; PCA over all coefficients 1; mutual information or another class-label criterion 0; studies comparing rules 1 [[14]](#ref-14). [concurrent] included 5, all Interspeech 2004. Keyword step: "mutual information" within 120 characters of visual, DCT, lip, mouth, video, pixel or image over all main texts, 74 matches; 1 earlier match, a 2003 thesis using it as an audio-video synchrony measure; the undated matches are all after 2005-04; the 12 earlier DCT recognizers with a stated rule were read at their selection passage, none with a class-label criterion. Deciding priors read: [[14]](#ref-14), [[9]](#ref-9), [[10]](#ref-10), [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8), [[2]](#ref-2), [[4]](#ref-4) (class-label LDA projection against PCA, an appearance front end outside the DCT count); state of the art: [[3]](#ref-3); also read: [[13]](#ref-13), [[11]](#ref-11), [[12]](#ref-12); [later] comparison with LDA: [[5]](#ref-5). Same-author priors: [[9]](#ref-9) (energy, included); Scanlon and Reilly, IEEE MMSP 2001 (doi:10.1109/MMSP.2001.962802), a visual feature analysis outside the collection, included and unclassified: its abstract compares geometric, pixel, downsampled and dynamic features and names no mutual information, the target does not cite it and states that only energy and variance had been used to select DCT features (Sec. 1), while the topic table M06/avsr-visual-feature-selection-and-reduction labels it a mutual-information ranking from a 2009 citing description; and the first author's 2003 audio-only phone recognizer with MI-selected features (the target's ref. 9, excluded as non-visual, like the audio and neural-network MI selection of its refs. 8 and 11). Known-item recall 1.0: both earlier DCT decoders the target cites that are in the collection were found.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Scanlon, P., Potamianos, G., Libal, V., Chu, S. M. “Mutual Information Based Visual Feature Selection for Lipreading.” *Interspeech 2004 - ICSLP, 8th International Conference on Spoken Language Processing, Jeju Island*, 2004, 2037–2040. doi:[10.21437/Interspeech.2004-423](https://doi.org/10.21437/Interspeech.2004-423). Target. [wiki: isca-scanlon04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scanlon04-interspeech/article.md) [wiki: isca-scanlon04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scanlon04_interspeech/article.md)
2. <a id="ref-2"></a>Potamianos, G., Neti, C. “Audio-visual speech recognition in challenging environments.” *8th European Conference on Speech Communication and Technology (Eurospeech 2003)*, 2003, 1293–1296. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; same studio split (5403 training, 623 test utterances), 29.46% multi-speaker visual-only WER. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-in-challenging-environments) [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
3. <a id="ref-3"></a>Potamianos, G., Scanlon, P. “Exploiting lower face symmetry in appearance-based automatic speechreading.” *Auditory-Visual Speech Processing 2005 (AVSP 2005)*, 2005, 79–84. <https://www.isca-archive.org/avsp_2005/potamianos05_avsp.html> Later; same group and test set, even-column energy templates meant to mimic the mutual-information masks, 28.2% visual-only WER. [later] [wiki: isca-potamianos05-sym](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos05-sym/article.md) [wiki: isca-potamianos05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos05_avsp/article.md)
4. <a id="ref-4"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *3rd International Conference on Spoken Language Processing (ICSLP 94), Yokohama*, 1994, 547–550. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; target ref. 3; 32 phone-trained LDA coefficients against 32 principal components. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
5. <a id="ref-5"></a>Gurban, M., Thiran, J. “Information Theoretic Feature Extraction for Audio-Visual Speech Recognition.” *IEEE Transactions on Signal Processing*, 2009, 57(12), 4765–4776. doi:[10.1109/TSP.2009.2026513](https://doi.org/10.1109/TSP.2009.2026513). Later; maximum-MI and redundancy-penalised selection of DCT coefficients against LDA on CUAVE. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/information-theoretic-feature-extraction-for-audio-visual-speech-recognition) [wiki: doi-10.1109-tsp.2009.2026513](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tsp.2009.2026513/article.md)
6. <a id="ref-6"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition.” *Workshop 2000 Final Report, Center for Language and Speech Processing, Johns Hopkins University*, 2000. <http://publications.idiap.ch/index.php/publications/showcite/glotinidiaprr0035> Prior; highest-energy DCT selection, then LDA and MLLT across stacked frames. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
7. <a id="ref-7"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-vocabulary audio-visual speech recognition by machines and humans.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). Prior; 24 highest-energy DCT coefficients. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans) [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
8. <a id="ref-8"></a>Potamianos, G., Neti, C., Deligne, S. “Joint audio-visual speech processing for recognition and enhancement.” *Auditory-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/potamianos03_avsp.html> Prior; same corpus, other partition, highest-energy DCT front end, 23.6% visual-only WER. [wiki: isca-potamianos03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_avsp/article.md)
9. <a id="ref-9"></a>Scanlon, P., Reilly, R., de Chazal, P. “Visual feature analysis for automatic speechreading.” *International Conference on Auditory-Visual Speech Processing (AVSP 2003)*, 2003, 127–132. <https://www.isca-archive.org/avsp_2003/scanlon03_avsp.html> Prior; same first author, 15, 28 or 36 highest-energy transform coefficients. [wiki: isca-scanlon03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-scanlon03_avsp/article.md)
10. <a id="ref-10"></a>Lee, J., Kim, J. “An efficient lipreading method using the symmetry of lip.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001. doi:[10.21437/Eurospeech.2001-292](https://doi.org/10.21437/Eurospeech.2001-292). Prior; all 256 DCT coefficients reduced by PCA after folding the mouth image. [wiki: isca-lee01b_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee01b_eurospeech/article.md)
11. <a id="ref-11"></a>Pass, A., Zhang, J., Stewart, D. “An investigation into features for multi-view lipreading.” *17th IEEE International Conference on Image Processing (ICIP 2010)*, 2010, 2417–2420. doi:[10.1109/ICIP.2010.5650963](https://doi.org/10.1109/ICIP.2010.5650963). Later; even-column energy selection. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-investigation-into-features-for-multi-view-lipreading) [wiki: doi-10.1109-icip.2010.5650963](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icip.2010.5650963/article.md)
12. <a id="ref-12"></a>Sui, C., Togneri, R., Bennamoun, M. “A cascade gray-stereo visual feature extraction method for visual and audio-visual speech recognition.” *Speech Communication*, 2017, 90, 26–38. doi:[10.1016/j.specom.2017.01.005](https://doi.org/10.1016/j.specom.2017.01.005). Later; 32 even-column DCT coefficients. [later] [wiki: doi-10.1016-j.specom.2017.01.005](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2017.01.005/article.md)
13. <a id="ref-13"></a>Koumparoulis, A., Potamianos, G., Mroueh, Y., Rennie, S. J. “Exploring ROI size in deep learning based lipreading.” *14th International Conference on Auditory-Visual Speech Processing (AVSP 2017)*, 2017, 64–69. doi:[10.21437/AVSP.2017-13](https://doi.org/10.21437/AVSP.2017-13). Later; same studio digit corpus, other partition, CNN-LSTM, 5.07% visual-only WER. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/exploring-roi-size-in-deep-learning-based-lipreading) [wiki: isca-koumparoulis17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-koumparoulis17_avsp/article.md)
14. <a id="ref-14"></a>Heckmann, M., Kroschel, K., Savariaux, C., Berthommier, F. “DCT-based video features for audio-visual speech recognition.” *7th International Conference on Spoken Language Processing (ICSLP 2002)*, 2002, 1925–1928. doi:[10.21437/ICSLP.2002-434](https://doi.org/10.21437/ICSLP.2002-434). Prior; target ref. 4; energy, variance and relative-variance selection compared. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dct-based-video-features-for-audio-visual-speech-recognition) [wiki: isca-heckmann02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann02_icslp/article.md)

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
- [`components/M06/visual-dct-coefficient-selection.csv`](../../components/M06/visual-dct-coefficient-selection.csv): M06 topic "visual-dct-coefficient-selection", every candidate paper with its decision (7345 slot-filled, 975 pattern match, usual design in 4, 6 read in full)


## More reviews in Lip & face video

- [Automatic Lips Reading for Audio-Visual Speech Processing and Recognition](../automatic-lips-reading-for-audio-visual-speech-processing-and-recognition/) (2004). No shared measure: 53.8% on its own 10 words with 5 unseen speakers, below 74.5% for an earlier 10-digit lip reader on unseen speakers; its four lip height and width features explain much of the gap.
- [Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition](../efficient-likelihood-computation-in-multi-stream-hmm-based-audio-visual-speech-recognition/) (2004). First audio-visual recognizer to pick visual Gaussians from another stream: 45 instead of 853 per frame at equal WER. Works only when that stream already holds the video features; speed never timed.
- [A New Posterior Based Audio-Visual Integration Method for Robust Speech Recognition](../a-new-posterior-based-audio-visual-integration-method-for-robust-speech-recognition/) (2005). No shared benchmark: tested only on the authors' ten-speaker digit set. Per-frame choice among audio, video and joint streams echoes earlier multi-stream rules; compared only with fixed weights.
- [A System for Audio-Visual Speech Recognition](../a-system-for-audio-visual-speech-recognition/) (2005). No shared benchmark at publication: 41% visual-only word accuracy on its own 100-word German corpus. Its lip feature had close 1996-97 precursors; no mouth-box DCT baseline, no audio-visual numbers.
- [Audio-Visual Speech Recognition with a Hybrid SVM-HMM System](../audio-visual-speech-recognition-with-a-hybrid-svm-hmm-system/) (2005). First audio-visual recognizer with SVM frame scoring; its 91% on Tulips1 at 10 dB noise trails an earlier Tulips1 system (94.8% at 6 dB), and no Gaussian-mixture baseline is run.
- [Exploiting lower face symmetry in appearance-based automatic speechreading](../exploiting-lower-face-symmetry-in-appearance-based-automatic-speechreading/) (2005). Level with the best on the 623-utterance IBM studio digit split (28.2% vs 28.56% WER); the symmetry idea predates it, and the gain is clear only up to 50 coefficients.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

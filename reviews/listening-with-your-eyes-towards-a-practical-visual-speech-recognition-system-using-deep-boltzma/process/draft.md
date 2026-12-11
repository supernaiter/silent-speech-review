# Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines

Chao Sui, Mohammed Bennamoun, Roberto Togneri. IEEE International Conference on Computer Vision (ICCV), 2015. [doi:10.1109/ICCV.2015.26](https://doi.org/10.1109/ICCV.2015.26)

## Verdict

On speaker-independent connected-digit lip reading of AusTalk (125 speakers, mean of three folds), the headline 69.1% word accuracy [[1]](#ref-1) is level with the authors' own earlier augmented deep bottleneck feature, 67.8% on the same protocol [[2]](#ref-2), a 1.3-point lead with no fold spread<!--calc-->; no later result exists on this protocol, and the same group's later 69.18% with a visual-only feature comes from 162 speakers and ten folds [[3]](#ref-3). Training the visual feature with clean audio is standard: Ngiam et al. did so, tested on video alone and gained on CUAVE [[4]](#ref-4). The front end, a multimodal deep Boltzmann machine (DBM) feeding DCT-augmented features into HMMs, is standard: the authors' earlier tandem pipeline with the autoencoder swapped for a DBM. The central claim, that inferred audio is what lifts accuracy, is unsupported, because the unimodal DBM set up in Sec. 4.3 has no reported result. The closing priority claim for reconstructing utterances from lip movements (Sec. 5) is contradicted by visual-to-acoustic estimation since 1999 [[5]](#ref-5), [[6]](#ref-6), and the inferred audio is not scored as audio (Sec. 4.4).

## Against the field, component by component

### M02 Training-only supervision: audio as a cue for the visual feature

**Usual approach:** 120 of 122 earlier lip-reading recognizers design or learn the visual feature from video alone; audio, where present, is a test-time stream or an alignment source (Appendix). The paper trains a joint audio-video DBM and, at test, samples audio features from the video (Sec. 3.4).

**State of the art:** no later system reports on this protocol; in 2017 the same group reached 69.18% on AusTalk digits with a visual-only cascade feature and no audio in training, on 162 speakers and ten folds [[3]](#ref-3).

The one earlier recognizer with this design is Ngiam et al.: their video-input autoencoder "is trained to reconstruct both modalities when given only video data" and beat video-only RBM features on CUAVE, 68.7% ± 1.8 against 65.4% ± 0.6 [[4]](#ref-4). The paper says this framework "failed to yield a better accuracy than the visual" learning framework (Sec. 2); that holds for Ngiam's bimodal-input variant, not for the cross-modally trained video model. The authors credit Srivastava and Salakhutdinov with multimodal DBMs for audio-visual recognition and draw their line at inferring the missing audio (Sec. 2), but Ngiam's video model also reconstructs audio from video. Verdict: standard.

The gain is not credited to the audio. Table 2 compares inferred audio (59.9%) with zero padding (34.2%), and the authors themselves explain that zeros make the model "fail to work properly" (Sec. 4.4): a broken input, not a control. The label-matched control is a video-only DBM of the same size, set up in Sec. 4.3 and absent from Tables 2-4. The inferred audio is computed from the same video, so any gain is a training effect that only this control can show.

### M06 Processing: DBM feature in a tandem HMM recognizer

**Usual approach:** 118 of 122 earlier lip-reading recognizers use hand-crafted or transform visual features; four learn the feature with a neural network, two of them feeding HMMs [[7]](#ref-7) (Appendix). The paper's pipeline (learned feature plus DCT, LDA, GMM-HMM) is the authors' ICASSP 2015 system with the stacked denoising autoencoder replaced by a multimodal DBM [[2]](#ref-2).

**State of the art:** at publication 67.8% on the same folds (2015) [[2]](#ref-2); the paper adds 1.3 points, a 4.0% relative cut in word error (32.2% to 30.9%)<!--calc-->. No later system reports on this protocol.

Most of the climb from 59.9% to 69.1% comes from LDA and DCT concatenation (Table 3), both from the earlier pipeline; the DBM's own share over the earlier autoencoder is the last 1.3 points, from three folds with no spread<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | AusTalk read four-digit strings, 125 speakers | Small read-speech audio-visual corpora | – | standard |
| M02 Training-only supervision | Audio in training only; audio inferred from video at test | Visual feature from video alone; of 122 prior recognizers (120) | – | standard |
| M03 Training and adaptation | 3 speaker folds; DBM pre-trained on AusTalk and AVLetters | Training on the target corpus | – | standard |
| M04 Use-time action | Voiced read speech, video only at test | Voiced speech video | – | standard |
| M05 Sensors | Mouth crop; LBP-TOP plus DCT | Mouth crops with appearance descriptors | – | standard |
| M06 Processing and decoding | Multimodal DBM feature + DCT, LDA, GMM-HMM | Hand-crafted visual features; of 122 prior recognizers (118) | – | standard |
| M07 Lexicon and LM | 11 whole-word HMMs, free digit-and-silence grammar | Word HMMs with a small grammar | – | standard |
| M08 Output | Digit word strings | Word strings | – | standard |
| M09 Confirmation | None | None in offline studies | – | not applicable |
| M10 Correction | None | None in offline studies | – | not applicable |
| M11 Reference construction | AusTalk prompts | Corpus prompts | – | standard |
| M12 Evaluation | Mean word accuracy over 3 speaker folds | Accuracy on speaker-independent folds | – | standard |
| M13 Device and cost | Offline GPU training | Offline processing | – | standard |

## Where the claims outrun the evidence

- "First work" to reconstruct utterances from lip movements (Sec. 5): Barker and Berthommier estimated speech acoustics from lip and jaw video in 1999 [[5]](#ref-5), Almajai et al. predicted MFCCs "solely from the visual features" in 2006 [[6]](#ref-6), and Le Cornu and Milner [concurrent] synthesised audio from visual features and had listeners judge it [[8]](#ref-8). The paper reports no distortion or listening measure for its inferred audio (Sec. 4.4).
- Three hand-crafted baselines in Table 4 (DCT + LDA 54.7%, DCT + MMI 52.3%, LBP-TOP + mRMR 53.1%) equal, to rounding, the planar rows of the same group's journal paper, 54.66%, 52.32% and 53.06%, stated there for 162 speakers in ten folds and received in November 2015 [[3]](#ref-3). Unless this is chance, one protocol statement is wrong, and the 69.1% is ranked against baselines of uncertain protocol.

## What the field needs next

- M02: a video-only DBM of identical size against the cross-modally trained one, on the same folds with per-fold accuracies.
- M08: score the inferred audio features (cepstral distortion, or an audio recognizer run on them).
- M12: release the fold assignment, report per-fold spread, and use one shared AusTalk protocol.

## Questions for the authors

- What accuracy did the unimodal DBM of Sec. 4.3 reach with the same LDA and DCT stages?
- Did the pooled AusTalk and AVLetters pre-training data include the test-fold speakers?
- Which stream was force-aligned for frame labels, and were test utterances aligned?
- Were the Table 4 baselines and the earlier 67.8% run on the same 125-speaker folds, and how do they relate to the 162-speaker figures of the journal paper?

## Appendix: literature search

- Population for both topics: one filtered lip-reading decoder population (optical-camera input with a lip-reading, VSR or AVSR task; versions merged by real title; perception, enhancement, synthesis, datasets, surveys and non-recognizers excluded), dated against 2015-12: 1,342 merged records; 869 included (122 prior, before 2015-06; 13 [concurrent]; 733 [later]; 1 date unresolved) and 473 excluded with reasons. Each prior study carries a design label (confirmed, unique studies).
- M02 audio-as-training-only-cue-for-visual-speech. Inclusion rule: recognizers labelled by whether parallel audio shapes the visual representation in training while the test input is video alone; alignment-only audio and test-time audio do not count. Topic table over the whole collection: 31 slot-filled, 91 keyword matches (unique studies). Labels over 122 prior studies: video alone 120; audio in training with video alone at test 1 [[4]](#ref-4); audio predicted from visual features as an analysis only 1 (Wojdel 2003). Outside the recognizer population and excluded from the count: [[5]](#ref-5), [[6]](#ref-6), [concurrent] [[8]](#ref-8). A wider screen over the 122 returns 5 studies, each checked at the matching passage; Ngiam et al. alone has the design. Known-item recall 1.0 (2 of 2 cited prior recognizers in the collection). Read: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[8]](#ref-8), [[3]](#ref-3).
- M06 deep-bottleneck-visual-features-lipreading. Inclusion rule: same population, labelled by visual front end. Topic table over the whole collection: 7,345 slot-filled, 975 keyword matches (unique studies). Labels over 122 prior studies: hand-crafted or transform features 118; neural feature learner 4 (Ngiam et al. 2011; Noda et al. 2014 and its journal version; Mroueh et al. 2015). Cited works with no record in the collection (Huang and Kingsbury 2013; Srivastava and Salakhutdinov 2012, 2014; [[2]](#ref-2)) are excluded from the count. Known-item recall 1.0 (4 of 4). State of the art: [[3]](#ref-3), [later], different protocol. Read: [[4]](#ref-4), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [listening-with-your-eyes-towards-a-practical-visual-speech-recognition-system-using-deep-boltzma.bib](listening-with-your-eyes-towards-a-practical-visual-speech-recognition-system-using-deep-boltzma.bib).

1. <a id="ref-1"></a>Sui, C., Bennamoun, M., Togneri, R. “Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines.” *IEEE International Conference on Computer Vision (ICCV)*, 2015, 154-162. doi:[10.1109/ICCV.2015.26](https://doi.org/10.1109/ICCV.2015.26). [wiki: iccv15-sui_dboltzmann](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv15-sui_dboltzmann/article.md)
2. <a id="ref-2"></a>Sui, C., Togneri, R., Bennamoun, M. “Extracting Deep Bottleneck Features for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2015, 1518-1522. doi:[10.1109/ICASSP.2015.7178224](https://doi.org/10.1109/ICASSP.2015.7178224). Target ref. [23]; result on the target protocol as reported in the target's Table 4.
3. <a id="ref-3"></a>Sui, C., Togneri, R., Bennamoun, M. “A Cascade Gray-Stereo Visual Feature Extraction Method for Visual and Audio-Visual Speech Recognition.” *Speech Communication*, 2017, 90, 26-38. doi:[10.1016/j.specom.2017.01.005](https://doi.org/10.1016/j.specom.2017.01.005). [later] [wiki: doi-10.1016-j.specom.2017.01.005](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2017.01.005/article.md)
4. <a id="ref-4"></a>Ngiam, J., Khosla, A., Kim, M., Nam, J., Lee, H., Ng, A. Y. “Multimodal Deep Learning.” *Proceedings of the 28th International Conference on Machine Learning (ICML)*, 2011, 689-696. <https://icml.cc/2011/papers/399_icmlpaper.pdf> [wiki: w2076462394-ngiamavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2076462394-ngiamavsr/article.md)
5. <a id="ref-5"></a>Barker, J. P., Berthommier, F. “Estimation of Speech Acoustics from Visual Speech Features: A Comparison of Linear and Non-Linear Models.” *Auditory-Visual Speech Processing (AVSP)*, 1999. <https://www.isca-archive.org/avsp_1999/barker99_avsp.html> [wiki: openaccess_avsp_barker99](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openaccess_avsp_barker99/article.md)
6. <a id="ref-6"></a>Almajai, I., Milner, B., Darch, J. “Analysis of Correlation between Audio and Visual Speech Features for Clean Audio Feature Prediction in Noise.” *Interspeech*, 2006. doi:[10.21437/Interspeech.2006-619](https://doi.org/10.21437/Interspeech.2006-619). [wiki: isca-almajai06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-almajai06_interspeech/article.md) [wiki: doi-10.21437-interspeech.2006-619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2006-619/article.md)
7. <a id="ref-7"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Lipreading using Convolutional Neural Network.” *Interspeech*, 2014, 1149-1153. doi:[10.21437/Interspeech.2014-293](https://doi.org/10.21437/Interspeech.2014-293). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-convolutional-neural-network) [wiki: isca-noda14-cnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14-cnnlip/article.md) [wiki: isca-noda14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14_interspeech/article.md)
8. <a id="ref-8"></a>Le Cornu, T., Milner, B. “Reconstructing Intelligible Audio Speech from Visual Speech Features.” *Interspeech*, 2015, 3355-3359. doi:[10.21437/Interspeech.2015-139](https://doi.org/10.21437/Interspeech.2015-139). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-intelligible-audio-speech-from-visual-speech-features) [wiki: doi-10.21437-interspeech.2015-139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2015-139/article.md) [wiki: isca-cornu15-v2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cornu15-v2speech/article.md) [wiki: isca-cornu15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cornu15_interspeech/article.md)

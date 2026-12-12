# Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines

Chao Sui, Mohammed Bennamoun, Roberto Togneri. IEEE International Conference on Computer Vision (ICCV), 2015. [doi:10.1109/ICCV.2015.26](https://doi.org/10.1109/ICCV.2015.26)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | AusTalk read four-digit strings, 125 speakers | Small read-speech audio-visual corpora |  | ● Standard (Digit subset only.) |
| M02 Teacher signal | Audio in training only; audio inferred from video at test | Visual feature from video alone; of 125 prior recognizers | 122 of 125 | ● Standard (As in Ngiam et al. 2011; no video-only DBM control.) |
| M03 Train / calibrate | 3 speaker folds; DBM pre-trained on AusTalk and AVLetters | Training on the target corpus |  | ● Standard (Test speakers in pre-training not stated.) |
| M04 Use-time act | Voiced read speech, video only at test | Voiced speech video |  | ● Standard (As in the field.) |
| M05 Sensing | Mouth crop; LBP-TOP plus DCT | Mouth crops with appearance descriptors |  | ● Standard (As in the field.) |
| M06 Decoding | Multimodal DBM feature + DCT, LDA, GMM-HMM | Hand-crafted visual features; of 125 prior recognizers | 118 of 125 | ● Standard (Earlier pipeline, autoencoder swapped for a DBM.) |
| M07 Runtime aids | 11 whole-word HMMs, free digit-and-silence grammar | Word HMMs with a small grammar |  | ● Standard (As in the field.) |
| M08 Output | Digit word strings | Word strings |  | ● Standard (Inferred audio not scored.) |
| M09 Confirmation | None | None in offline studies |  | – Not applicable (Offline study.) |
| M10 Correction | None | None in offline studies |  | – Not applicable (Offline study.) |
| M11 Eval reference | AusTalk prompts | Corpus prompts |  | ● Standard (As in the field.) |
| M12 Evaluation | Mean word accuracy over 3 speaker folds | Accuracy on speaker-independent folds |  | ● Standard (No spread; baselines match another protocol.) |
| M13 Hardware & limits | Offline GPU training | Offline processing |  | ● Standard (No run time reported.) |

</details>

## Verdict

On speaker-independent connected-digit lip reading of AusTalk (125 speakers, mean of three folds), the headline 69.1% word accuracy [[1]](#ref-1) is level with the authors' earlier augmented deep bottleneck feature, 67.8% as listed in Table 4 without a stated protocol [[2]](#ref-2), a 1.3-point lead with no fold spread<!--calc-->; today the same group's 69.18%, with gray video plus stereo depth on 162 speakers and ten folds [[3]](#ref-3), ties it if Table 4 belongs to that protocol and is otherwise not comparable. Training the visual feature with clean audio is not new: Ngiam et al. did so in 2011, tested on video alone and gained on CUAVE [[4]](#ref-4). The front end, a multimodal deep Boltzmann machine (DBM) feeding DCT-augmented features into HMMs, is standard: the authors' earlier tandem pipeline with the autoencoder swapped for a DBM. The central claim, that inferred audio is what lifts accuracy, is unsupported, because the unimodal DBM set up in Sec. 4.3 has no reported result. The closing priority claim for reconstructing utterances from lip movements (Sec. 5) is contradicted by video-based estimation of speech acoustics since 1999 [[5]](#ref-5), [[6]](#ref-6), and the inferred audio is not scored as audio (Sec. 4.4).

## Against the field, component by component

### M02 Training-only supervision: audio as a cue for the visual feature

**Usual approach:** 122 of 125 earlier lip-reading recognizers design or learn the visual feature from video alone; audio, where present, is a test-time stream or an alignment source (Appendix). The paper trains a joint audio-video DBM and, at test, samples audio features from the video (Sec. 3.4).

**State of the art:** in 2017 the same group reached 69.18% on AusTalk digits with gray video plus stereo depth and no audio in training (gray video alone: 57.24%), on 162 speakers and ten folds [[3]](#ref-3).

The one earlier recognizer with this design is Ngiam et al.: their video-input autoencoder "is trained to reconstruct both modalities when given only video data" and beat video-only RBM features on CUAVE, 68.7% ± 1.8 against 65.4% ± 0.6 (± 2 s.d. over initializations) [[4]](#ref-4). The paper says this framework "failed to yield a better accuracy than the visual" learning framework (Sec. 2); that holds for Ngiam's bimodal-input variant, not for the cross-modally trained video model. The authors draw their line at inferring the missing audio (Sec. 2), but Ngiam's video model also reconstructs audio from video. Verdict: standard.

The gain is not credited to the audio. Table 2 compares inferred audio (59.9%) with zero padding (34.2%), and the authors themselves explain that zeros make the model "fail to work properly" (Sec. 4.4): a broken input, not a control. The label-matched control is a video-only DBM of the same size, set up in Sec. 4.3 and absent from Tables 2-4. The inferred audio is computed from the same video, so any gain is a training effect that only this control can show.

### M06 Processing: DBM feature in a tandem HMM recognizer

**Usual approach:** 118 of 125 earlier lip-reading recognizers use hand-crafted or transform visual features; seven learn the feature with a neural network, four of them feeding HMMs [[7]](#ref-7) (Appendix). The paper's pipeline (learned feature plus DCT, LDA, GMM-HMM) is the authors' ICASSP 2015 system with the stacked denoising autoencoder replaced by a multimodal DBM [[2]](#ref-2).

**State of the art:** at publication 67.8% (2015), as listed in Table 4 [[2]](#ref-2); the paper adds 1.3 points, a 4.0% relative cut in word error (32.2% to 30.9%)<!--calc-->; the later 69.18% is discussed above.

All of the climb from 59.9% to 69.1% (9.2 points) comes from LDA and DCT concatenation (Table 3), both from the earlier pipeline<!--calc-->; the DBM's own share over the earlier autoencoder is the last 1.3 points, from three folds with no spread<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | AusTalk read four-digit strings, 125 speakers | Small read-speech audio-visual corpora | – | standard |
| M02 Training-only supervision | Audio in training only; audio inferred from video at test | Visual feature from video alone; of 125 prior recognizers (122) | – | standard |
| M03 Training and adaptation | 3 speaker folds; DBM pre-trained on AusTalk and AVLetters | Training on the target corpus | – | standard |
| M04 Use-time action | Voiced read speech, video only at test | Voiced speech video | – | standard |
| M05 Sensors | Mouth crop; LBP-TOP plus DCT | Mouth crops with appearance descriptors | – | standard |
| M06 Processing and decoding | Multimodal DBM feature + DCT, LDA, GMM-HMM | Hand-crafted visual features; of 125 prior recognizers (118) | – | standard |
| M07 Lexicon and LM | 11 whole-word HMMs, free digit-and-silence grammar | Word HMMs with a small grammar | – | standard |
| M08 Output | Digit word strings | Word strings | – | standard |
| M09 Confirmation | None | None in offline studies | – | not applicable |
| M10 Correction | None | None in offline studies | – | not applicable |
| M11 Reference construction | AusTalk prompts | Corpus prompts | – | standard |
| M12 Evaluation | Mean word accuracy over 3 speaker folds | Accuracy on speaker-independent folds | – | standard |
| M13 Device and cost | Offline GPU training | Offline processing | – | standard |

## Where the claims outrun the evidence

- "First work" to reconstruct utterances from lip movements (Sec. 5): Barker and Berthommier estimated speech acoustics from lip and jaw video in 1999 [[5]](#ref-5), Almajai et al. predicted MFCCs "solely from the visual features" in 2006 [[6]](#ref-6), and Le Cornu and Milner [concurrent] synthesised audio from visual features and had listeners judge it [[8]](#ref-8). The paper reports no distortion or listening measure for its inferred audio (Sec. 4.4).
- All six hand-crafted baselines in Table 4 (54.7%, 52.3%, 52.2%, 51.1%, 52.5%, 53.1%) equal, to rounding, the planar rows of the same group's journal paper (54.66%, 52.32%, 52.21%, 51.14%, 52.46%, 53.06%), stated there for 162 speakers in ten folds and received in November 2015 [[3]](#ref-3). One of the two protocol statements is wrong, and the 69.1% is ranked against rows of uncertain protocol.

## What the field needs next

- M02: a video-only DBM of identical size against the cross-modally trained one, on the same folds with per-fold accuracies.
- M08: score the inferred audio features (cepstral distortion, or an audio recognizer run on them).
- M12: release the fold assignment and per-fold spread on one shared AusTalk protocol.

## Questions for the authors

- What accuracy did the unimodal DBM of Sec. 4.3 reach with the same LDA and DCT stages?
- Did the pooled AusTalk and AVLetters pre-training data include the test-fold speakers?
- Which stream was force-aligned for frame labels, and were test utterances aligned?
- Were the Table 4 baselines and the earlier 67.8% run on the 125-speaker folds or on the 162-speaker protocol of the journal paper?

## Appendix: literature search

- Population for both topics: one filtered lip-reading decoder population (optical-camera input with a lip-reading, VSR or AVSR task; versions merged by real title; perception, enhancement, synthesis, datasets, surveys and non-recognizers excluded), dated against 2015-12: 1,342 merged records; 869 included (122 prior, before 2015-06; 13 [concurrent]; 733 [later]; 1 date unresolved) and 473 excluded with reasons; three prior recognizers the target cites with no source text in the collection are added (Huang and Kingsbury 2013; Srivastava and Salakhutdinov 2014; [[2]](#ref-2)), labelled from the target's own description, giving 125 prior; Srivastava and Salakhutdinov 2012 (image and text) is excluded. Each prior study carries a design label (confirmed, unique studies).
- M02 audio-as-training-only-cue-for-visual-speech. Inclusion rule: recognizers labelled by whether parallel audio shapes the visual representation in training while the test input is video alone; alignment-only audio and test-time audio do not count. Topic table over the whole collection: 31 slot-filled, 91 keyword matches (unique studies). Labels over 125 prior studies: video alone 122; audio in training with video alone at test 1 [[4]](#ref-4); audio predicted from visual features as an analysis only 1 (Wojdel 2003); undetermined 1 (Srivastava and Salakhutdinov 2014). Outside the recognizer population and excluded from the count: [[5]](#ref-5), [[6]](#ref-6), [concurrent] [[8]](#ref-8). A wider screen over the 122 with source text returns 5 studies, each checked at the matching passage; Ngiam et al. alone has the design. Known-item recall 1.0 (2 of 2 cited prior recognizers in the collection). Read: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[8]](#ref-8), [[3]](#ref-3).
- M06 deep-bottleneck-visual-features-lipreading. Inclusion rule: same population, labelled by visual front end. Topic table over the whole collection: 7,345 slot-filled, 975 keyword matches (unique studies). Labels over 125 prior studies: hand-crafted or transform features 118; neural feature learner 7 (Ngiam et al. 2011; Noda et al. 2014 and its journal version; Mroueh et al. 2015; Huang and Kingsbury 2013; Srivastava and Salakhutdinov 2014; [[2]](#ref-2)), 4 of them into HMMs. Known-item recall 1.0 (4 of 4). State of the art: [[3]](#ref-3), [later], protocol of Table 4 unresolved. Read: [[4]](#ref-4), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Sui, C., Bennamoun, M., Togneri, R. “Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines.” *IEEE International Conference on Computer Vision (ICCV)*, 2015, 154-162. doi:[10.1109/ICCV.2015.26](https://doi.org/10.1109/ICCV.2015.26). [wiki: iccv15-sui_dboltzmann](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iccv15-sui_dboltzmann/article.md)
2. <a id="ref-2"></a>Sui, C., Togneri, R., Bennamoun, M. “Extracting Deep Bottleneck Features for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2015, 1518-1522. doi:[10.1109/ICASSP.2015.7178224](https://doi.org/10.1109/ICASSP.2015.7178224). Target ref. [23]; result on the target protocol as reported in the target's Table 4.
3. <a id="ref-3"></a>Sui, C., Togneri, R., Bennamoun, M. “A Cascade Gray-Stereo Visual Feature Extraction Method for Visual and Audio-Visual Speech Recognition.” *Speech Communication*, 2017, 90, 26-38. doi:[10.1016/j.specom.2017.01.005](https://doi.org/10.1016/j.specom.2017.01.005). [later] [wiki: doi-10.1016-j.specom.2017.01.005](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2017.01.005/article.md)
4. <a id="ref-4"></a>Ngiam, J., Khosla, A., Kim, M., Nam, J., Lee, H., Ng, A. Y. “Multimodal Deep Learning.” *Proceedings of the 28th International Conference on Machine Learning (ICML)*, 2011, 689-696. <https://icml.cc/2011/papers/399_icmlpaper.pdf> [wiki: w2076462394-ngiamavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2076462394-ngiamavsr/article.md)
5. <a id="ref-5"></a>Barker, J. P., Berthommier, F. “Estimation of Speech Acoustics from Visual Speech Features: A Comparison of Linear and Non-Linear Models.” *Auditory-Visual Speech Processing (AVSP)*, 1999. <https://www.isca-archive.org/avsp_1999/barker99_avsp.html> [wiki: openaccess_avsp_barker99](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openaccess_avsp_barker99/article.md)
6. <a id="ref-6"></a>Almajai, I., Milner, B., Darch, J. “Analysis of Correlation between Audio and Visual Speech Features for Clean Audio Feature Prediction in Noise.” *Interspeech*, 2006. doi:[10.21437/Interspeech.2006-619](https://doi.org/10.21437/Interspeech.2006-619). [wiki: isca-almajai06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-almajai06_interspeech/article.md) [wiki: doi-10.21437-interspeech.2006-619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2006-619/article.md)
7. <a id="ref-7"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Lipreading using Convolutional Neural Network.” *Interspeech*, 2014, 1149-1153. doi:[10.21437/Interspeech.2014-293](https://doi.org/10.21437/Interspeech.2014-293). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-convolutional-neural-network) [wiki: isca-noda14-cnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14-cnnlip/article.md) [wiki: isca-noda14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14_interspeech/article.md)
8. <a id="ref-8"></a>Le Cornu, T., Milner, B. “Reconstructing Intelligible Audio Speech from Visual Speech Features.” *Interspeech*, 2015, 3355-3359. doi:[10.21437/Interspeech.2015-139](https://doi.org/10.21437/Interspeech.2015-139). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-intelligible-audio-speech-from-visual-speech-features) [wiki: doi-10.21437-interspeech.2015-139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2015-139/article.md) [wiki: isca-cornu15-v2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cornu15-v2speech/article.md) [wiki: isca-cornu15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cornu15_interspeech/article.md)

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
- [`components/M02/audio-as-training-only-cue-for-visual-speech.csv`](../../components/M02/audio-as-training-only-cue-for-visual-speech.csv): M02 topic "audio-as-training-only-cue-for-visual-speech", every candidate paper with its decision (31 slot-filled, 91 pattern match, usual design in 12, 5 read in full)
- [`components/M06/deep-bottleneck-visual-features-lipreading.csv`](../../components/M06/deep-bottleneck-visual-features-lipreading.csv): M06 topic "deep-bottleneck-visual-features-lipreading", every candidate paper with its decision (7345 slot-filled, 975 pattern match, usual design in 96, 7 read in full)


## More reviews in Lip & face video

- [Audio-visual speech recognition using deep learning](../audio-visual-speech-recognition-using-deep-learning/) (2015). Both front ends are new to their 2014 populations but transfer outside designs without repetition (decoding standard); stream weights and depth are tuned on the test words (evaluation behind).
- [Deep Multi-Modal Learning for Audio-Visual Speech Recognition](../deep-multimodal-learning-for-audio-visual-speech-recognition/) (2015). Bilinear softmax is new for AVSR (0 of 70 prior decoders) but loses alone; hidden-layer fusion repeats 1990s MLP work (decoding standard); no decoding, unlike earlier IBM work (evaluation behind).
- [Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition](../determining-an-optimal-set-of-flesh-points-on-tongue-lips-and-jaw-for-continuous-silent-speech-r/) (2015). EMA-only phoneme error on MOCHA-TIMIT (38.24% four coils, 35.20% five, female) is level with earlier results; coil gaps match the spread between the group's own reports, so "optimal" is unshown.
- [Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition](../integration-of-deep-bottleneck-features-for-audio-visual-speech-recognition/) (2015). Per-stream bottleneck features in a multi-stream HMM follow Noda et al., beat a weak MFCC baseline and lack a hand-crafted multi-stream control; weights tuned on test (evaluation behind).
- [Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition](../recognition-of-isolated-words-using-zernike-and-mfcc-features-for-audio-visual-speech-recognition/) (2015). 63.88% visual-only accuracy on 12 Marathi words, a task no other study reports; Zernike lip features were not new, their claimed edge is untested, and the confusion matrix does not add up.
- [Reconstructing intelligible audio speech from visual speech features](../reconstructing-intelligible-audio-speech-from-visual-speech-features/) (2015). Visual-feature regression and noise excitation are standard; listener scores lack the spread 4 earlier tests report (evaluation, behind); audio-only peaks at 40.0% without oracle excitation.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

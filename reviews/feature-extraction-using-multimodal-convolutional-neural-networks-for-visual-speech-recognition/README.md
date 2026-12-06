# Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition

Tatulli E, Hueber T. Proc. IEEE ICASSP 2017, pp. 2971–2975. [doi:10.1109/ICASSP.2017.7952701](https://doi.org/10.1109/ICASSP.2017.7952701)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read French sentences, one speaker | Read sentences |  | ● Standard (Corpus of [@hueber2016].) |
| M02 Teacher signal | Phone labels from audio forced alignment | Audio-aligned frame labels |  | ● Standard (As in [@noda2014].) |
| M03 Train / calibrate | 8-fold CV; penalty and weights tuned on training folds | Per-speaker training |  | ● Standard (Held-out tuning in [@hueber2016].) |
| M04 Use-time act | Vocalized speech, audio recorded | Vocalized or silent |  | ● Standard (Silent articulation untested.) |
| M05 Sensing | Ultrasound 60 fps plus lip camera, helmet | Ultrasound plus lips |  | ● Standard (Corpus of [@hueber2016].) |
| M06 Decoding | CNN features (joint or separate) into triphone GMM-HMM | PCA or DCT features | 11 of 11 | ● Standard (Supervision confounded; joint gain within interval.) |
| M07 Runtime aids | No lexicon or language model | Phone loop or bigram |  | ● Standard (Stated choice (Sec. 3.2).) |
| M08 Output | Phone sequence | Phones or words |  | ● Standard (Phone output, as in [@hueber2016].) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Forced-aligned, manually checked transcripts | Corpus transcripts |  | ● Standard (Audio forced alignment, manually checked (Sec. 3.1).) |
| M12 Evaluation | Phone accuracy, one speaker, interval about 1.5% | Vocalized test only | 7 of 11 | ● Standard (No spread over folds or runs.) |
| M13 Hardware & limits | Laboratory helmet; no timing | Laboratory prototype |  | ✕ Not reported (Practical claim without timing.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the image features (M06): CNNs trained on audio-aligned phone labels replace EigenTongue/EigenLips PCA ahead of an unchanged triphone GMM-HMM. This is standard: all 11 prior ultrasound recognizers (confirmed, Appendix) use PCA or DCT, so learned features are new to ultrasound recognition, but the design is the lip CNN-to-HMM pipeline of Noda et al. [[2]](#ref-2) given a second stream, and per-stream and fused learned features predate it in audio-visual recognition [[3]](#ref-3), [[4]](#ref-4). The gain over PCA (Table 1) pits phone-supervised against unsupervised features. Joint modelling, the named contribution, is not shown: S4 beats S2 by 0.5 points (inference), inside the interval, as the authors concede (Sec. 4). The evaluation (M12) is standard for the lineage, so "only 4% lower" than audio (Abstract) holds for vocalized speech only; on constrained VCV items from the same speaker, phone accuracy fell from 59.3% vocalized to 44.3% silent [[5]](#ref-5).

## Against the field, component by component

### M06 Processing: learned image features

**Usual approach:** All 11 prior ultrasound recognizers (confirmed, Appendix) code tongue and lip images as PCA or DCT coefficients, decoded by HMMs in 10 and by dynamic time warping in 1 [[6]](#ref-6) [[7]](#ref-7), [[5]](#ref-5), [[8]](#ref-8). The paper instead takes features from CNNs trained on frame phone labels, as Noda et al. did on mouth images for isolated words [[2]](#ref-2), its cited precedent (Sec. 1). Outside ultrasound, per-modality deep bottleneck features in multi-stream HMMs [[3]](#ref-3) and hidden-layer fusion of separately trained modality networks [[4]](#ref-4) are prior; learned autoencoder features for an ultrasound DNN-HMM are [concurrent] [[9]](#ref-9).

**State of the art:** No later study in the Appendix population reports phone accuracy on ultrasound plus lips without a language model. On the Silent Speech Challenge (one silently articulating English speaker, WSJ language model), denoising convolutional autoencoder features reach 6.17% WER against 6.45% for DCT in the same DNN-HMM (2019) [[10]](#ref-10): unsupervised learned features barely beat DCT. Metric and language model differ, so no gap is drawn.

CNN features gain 3.1 points with early fusion (77.8% against 74.7%) and 6.8 with middle fusion (79.9% against 73.1%), cutting phone errors by 12% and 25% (inference), beyond the interval of about 1.5%. PCA keeps the eigenvectors carrying 80% of pixel variance (Sec. 3.3) and sees no labels, so convolution and supervision are confounded. The lineage disagrees on the alternatives: in [[7]](#ref-7) LDA and DCT "were unable to improve" on PCA, while DCT beat PCA by about 5% word accuracy on a silent, language-model setup [[8]](#ref-8). The PCA baselines (74.7%, 73.1%) sit below the 77.6% of [[5]](#ref-5) for the same speaker and split, but that study ignores voicing-only confusions and uses 33 classes, 25 EigenLips and validation-tuned stream weights, so the gap may be scoring, not a weak baseline. S3, whose 34-unit fusion layer is the joint feature, is the worst CNN system (75.8%). Verdict: standard; shown once, on one speaker.

### M12 Evaluation: one speaker, vocalized speech

**Usual approach:** Before the target, 7 of 11 ultrasound recognizers (confirmed, Appendix) test only vocalized speech, as [[7]](#ref-7); 4 test silent articulation, including [[6]](#ref-6), [[8]](#ref-8) and [[5]](#ref-5); every model covers one speaker. The target follows the majority: one male French speaker recorded with audio (Sec. 3.1), 8-fold cross-validation, no language model.

**State of the art:** Training on modal speech and testing silent speech across 82 speakers, word error rises from 29.59% to 38.42% speaker-dependent and from 39.79% to 70.21% multi-speaker (2021) [later] [[11]](#ref-11), with an in-domain bigram; the metric differs, so no gap is drawn.

The ASR reaches 84% and S4 80.4% (Table 1), 3.6 points apart (inference) on the vocalized speech that also supplied the phone labels (Sec. 3.1). [[5]](#ref-5) measured the silent case only on 100 VCV items under a carrier-sentence grammar (59.3% to 44.3%, a 25% relative drop, inference), and [[6]](#ref-6) found that vocalized-trained systems degrade on silent articulation while silent training recovers much of the loss. No spread over folds or runs is given (Sec. 3.2). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read French sentences, one speaker | Read sentences | – | standard |
| M02 Training-only supervision | Phone labels from audio forced alignment | Audio-aligned frame labels | – | standard |
| M03 Training and adaptation | 8-fold CV; penalty and weights tuned on training folds | Per-speaker training | – | standard |
| M04 Use-time action | Vocalized speech, audio recorded | Vocalized or silent | – | standard |
| M05 Sensors | Ultrasound 60 fps plus lip camera, helmet | Ultrasound plus lips | – | standard |
| M06 Processing and decoding | CNN features (joint or separate) into triphone GMM-HMM | PCA or DCT features (confirmed 11) | [[10]](#ref-10) (2019): 6.17% WER vs 6.45% DCT, SSC, WSJ LM | standard |
| M07 Lexicon and LM | No lexicon or language model | Phone loop or bigram | – | standard |
| M08 Output | Phone sequence | Phones or words | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Forced-aligned, manually checked transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Phone accuracy, one speaker, interval about 1.5% | Vocalized test only (confirmed 7) | [[11]](#ref-11) (2021): silent WER 38.42% SD, 70.21% multi-speaker | standard |
| M13 Device and cost | Laboratory helmet; no timing | Laboratory prototype | – | not reported |

## Where the claims outrun the evidence

- ASR as "the upper bound reachable by a VSR system" (Sec. 3.3) holds for vocalized speech only [[5]](#ref-5).
- The title presents the multimodal CNN as the proposal, but S4 and S2 differ inside the interval; the authors say so (Sec. 4, Sec. 5), so the text is honest and the framing overstates.
- CNN structure was kept because it "provides satisfying results" (Sec. 3.2), selection data unnamed; insertion penalty and stream weights are tuned on the training set, whereas [[5]](#ref-5) held out 27 sentences.

## What the field needs next

- M06: an LDA or linear layer on the same 30 PCA coefficients, trained on the same labels and scored the same way, to separate convolution from supervision.
- M06 and M12: S2 against S4 on several speakers, e.g. the corpus of [[11]](#ref-11), with repeated runs and a paired per-sentence test.
- M04 and M12: train and test on the same speaker's silent recordings; silent training recovers much of the loss [[6]](#ref-6), but labels cannot come from simultaneous audio, so label transfer (M02) comes first.

## Questions for the authors

- Were the CNNs and PCA bases retrained inside each fold?
- Which data selected the CNN structure?
- Does Tp count voicing-only confusions as errors?
- Is "∼1.5%" the half-width or full width of the interval?

## Appendix: literature search

- M06 ultrasound-tongue-speech-recognition (published topic table, appended). Inclusion rule: ultrasound tongue recognizers, with or without lip video, that output phones, words or sentences as text and report a recognition or phonetic-decoding score; reviews, synthesis studies without a scored decoding step, phonetics or clinical studies, classifiers without text output and non-ultrasound studies excluded; versions merged by title; dated against 2017-03 (prior before 2016-09, [concurrent] 2016-09 to 2017-09). Ledger counts: slot-filled 7,345 unique studies (M06); pattern match 38 unique studies, plus 2 by citation tracking. Decisions: 11 prior studies included, 1 [concurrent], 11 [later]; 12 excluded (reviews, synthesis, phonetics, clinical, EMA, classifiers) plus the target. Usual design at the target's time (confirmed): PCA or DCT image features in 11 of 11, HMM decoding in 10, learned neural image features in 0. Read (sections): [[5]](#ref-5) Secs. 3.3–4.2, Tables 1 and 3; [[2]](#ref-2) in full; [[8]](#ref-8) Secs. 2, 5; [[7]](#ref-7) Secs. 1–2; [[3]](#ref-3) and [[4]](#ref-4) Abstract and method; [[10]](#ref-10) Abstract, Table 2. Known-item recall 0.67.
- M12 ultrasound-recognition-test-condition. Inclusion rule: the same population and dating, classified by the articulation of the test data and the speakers per model. Ledger counts: slot-filled 6,960 unique studies (M12); pattern match 38 unique studies. Usual design (confirmed, 11 prior studies): vocalized test only 7 (Hueber et al. 2007, 2008, 2009, 2010, 2011, 2012; Cai et al. 2011, ICPhS); silent articulation tested 4 (Florescu et al. 2010; Cai et al. 2011, Interspeech; Denby et al. 2011; Hueber and Bailly 2016); one speaker per model 11, more than one speaker studied 2. Read (sections): [[5]](#ref-5) Sec. 4.2.1, Table 3; [[7]](#ref-7) Sec. 1; [[6]](#ref-6) Abstract, Sec. 4.2; [[8]](#ref-8) Sec. 2; [[11]](#ref-11) Secs. 3.2–3.3, Table 1. Known-item recall 0.75.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Tatulli, E., Hueber, T. “Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition.” *2017 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 2971-2975. doi:[10.1109/ICASSP.2017.7952701](https://doi.org/10.1109/ICASSP.2017.7952701). Target. [wiki: icassp2017-tatulli-multimodal-cnn-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2017-tatulli-multimodal-cnn-vsr/article.md)
2. <a id="ref-2"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Lipreading using Convolutional Neural Network.” *Proc. Interspeech 2014*, 2014, 1149-1153. doi:[10.21437/Interspeech.2014-293](https://doi.org/10.21437/Interspeech.2014-293). Prior; reference [15] of the target; deciding prior for M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-convolutional-neural-network) [wiki: isca-noda14-cnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14-cnnlip/article.md)
3. <a id="ref-3"></a>Ninomiya, H., Kitaoka, N., Tamura, S., Iribe, Y., Takeda, K. “Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition.” *Proc. Interspeech 2015*, 2015, 563-567. doi:[10.21437/Interspeech.2015-204](https://doi.org/10.21437/Interspeech.2015-204). Prior; per-modality deep bottleneck features combined in multi-stream HMMs. [wiki: isca-ninomiya15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ninomiya15_interspeech/article.md) [wiki: isca-ninomiya15-dbnf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ninomiya15-dbnf/article.md)
4. <a id="ref-4"></a>Mroueh, Y., Marcheret, E., Goel, V. “Deep Multi-Modal Learning for Audio-Visual Speech Recognition.” *arXiv preprint*, 2015. arXiv:[1501.05396](https://arxiv.org/abs/1501.05396). Prior; separately trained modality networks fused at their final hidden layers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-multimodal-learning-for-audio-visual-speech-recognition) [wiki: arxiv-1501.05396](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1501.05396/article.md)
5. <a id="ref-5"></a>Hueber, T., Bailly, G. “Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM.” *Computer Speech & Language*, 2016, 36, 274-293. doi:[10.1016/j.csl.2015.03.005](https://doi.org/10.1016/j.csl.2015.03.005). Prior; reference [10] of the target (same corpus and baseline); deciding prior for M06 and M12. [wiki: doi-10.1016-j.csl.2015.09.008](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.09.008/article.md)
6. <a id="ref-6"></a>Florescu, V., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010, 450-453. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). Prior; deciding prior for M12 (silent test). [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md) [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md) [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md)
7. <a id="ref-7"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Speech Communication*, 2010, 52(4), 288-300. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). Prior; reference [1] of the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)
8. <a id="ref-8"></a>Cai, J., Denby, B., Roussel, P., Dreyfus, G., Crevier-Buchman, L. “Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model.” *Proc. Interspeech 2011*, 2011, 1005-1008. doi:[10.21437/Interspeech.2011-410](https://doi.org/10.21437/Interspeech.2011-410). Prior; deciding prior for M06 (DCT versus PCA) and M12 (silent test). [wiki: isca-cai11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11_interspeech/article.md) [wiki: isca-cai11-lightssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11-lightssi/article.md)
9. <a id="ref-9"></a>Ji, Y., Liu, L., Wang, H., Liu, Z., Niu, Z., Denby, B. “Updating the Silent Speech Challenge Benchmark with Deep Learning.” *Speech Communication*, 2018, 98, 42-50. doi:[10.1016/j.specom.2018.02.002](https://doi.org/10.1016/j.specom.2018.02.002). arXiv:[1709.06818](https://arxiv.org/abs/1709.06818). Deep autoencoder tongue and lip features in a DNN-HMM; cites Liu et al., ISCSLP 2016 (doi:10.1109/ISCSLP.2016.7918434) as its ref. [59]. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/updating-the-silent-speech-challenge-benchmark-with-deep-learning) [wiki: arxiv-1709.06818](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.06818/article.md) [wiki: doi-10.1016-j.specom.2018.02.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2018.02.002/article.md)
10. <a id="ref-10"></a>Li, B., Xu, K., Feng, D., Mi, H., Wang, H., Zhu, J. “Denoising Convolutional Autoencoder Based B-mode Ultrasound Tongue Image Feature Extraction.” *arXiv preprint*, 2019. arXiv:[1903.00888](https://arxiv.org/abs/1903.00888). State of the art for ultrasound image features (SSC WER). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/denoising-convolutional-autoencoder-based-b-mode-ultrasound-tongue-image-feature-extraction) [wiki: arxiv-1903.00888](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1903.00888/article.md)
11. <a id="ref-11"></a>Ribeiro, M. S., Eshky, A., Richmond, K., Renals, S. “Silent versus Modal Multi-Speaker Speech Recognition from Ultrasound and Video.” *Proc. Interspeech 2021*, 2021. doi:[10.21437/Interspeech.2021-23](https://doi.org/10.21437/Interspeech.2021-23). arXiv:[2103.00333](https://arxiv.org/abs/2103.00333). Multi-speaker tongue and lip recognition with per-modality bottleneck features. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-versus-modal-multi-speaker-speech-recognition-from-ultrasound-and-video) [wiki: arxiv-2103.00333](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2103.00333/article.md) [wiki: isca-ribeiro21-silentus](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ribeiro21-silentus/article.md) [wiki: isca-ribeiro21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ribeiro21_interspeech/article.md) [wiki: doi-10.21437-interspeech.2021-23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2021-23/article.md)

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
- [`components/M06/ultrasound-tongue-speech-recognition.csv`](../../components/M06/ultrasound-tongue-speech-recognition.csv): M06 topic "ultrasound-tongue-speech-recognition", every candidate paper with its decision (7345 slot-filled, 38 pattern match, usual design in 15, 5 read in full)
- [`components/M12/ultrasound-recognition-test-condition.csv`](../../components/M12/ultrasound-recognition-test-condition.csv): M12 topic "ultrasound-recognition-test-condition", every candidate paper with its decision (6960 slot-filled, 38 pattern match, usual design in 7, 8 read in full)


## More reviews in Lip & face video

- [Combining Residual Networks with LSTMs for Lipreading](../combining-residual-networks-with-lstms-for-lipreading/) (2017). 3D-conv + ResNet + Bi-LSTM (M06), which became the field default, and per-step training (M03) are standard only for lack of run counts; 83.0% trails audio-supervised 93.2% today.
- [Comparing Phonemes and Visemes with DNN-based Lipreading](../comparing-phonemes-and-visemes-with-dnn-based-lipreading/) (2017). Phoneme vs viseme units (M08) and DNN-HMM (M06) are standard: Howell 2016 had the same direction and rejected the homophone account used here; word scores rest on an unablated bigram.
- [Exploring ROI size in deep learning based lipreading](../exploring-roi-size-in-deep-learning-based-lipreading/) (2017). ROI coverage and resolution (M05) are standard: compared before, one corpus, no spread reported; the 27% gain mixes coverage with resolution; 5 of 7 within-row rank gaps are within test noise.
- [Generating Intelligible Audio Speech From Visual Speech](../generating-intelligible-audio-speech-from-visual-speech/) (2017). Codebook classification (M06) and training-mean excitation (M08) are standard; the controlled gain over windowed regression is 7.2 points, untested, on two speaker-dependent GRID speakers.
- [Improved Speech Reconstruction from Silent Video](../improved-speech-reconstruction-from-silent-video/) (2017). Optical-flow tower (M05) and mel-to-linear post-net (M06) are standard: no flow gain in Table 5; trails Le Cornu on S3; no listener test (M12); Lip2Wav's re-run: 27.83% vs 14.08% WER.
- [Improving Speaker-Independent Lipreading with Domain-Adversarial Training](../improving-speaker-independent-lipreading-with-domain-adversarial-training/) (2017). Adversarial speaker removal (M03) is ahead for non-acoustic decoders and repeats over 10 speakers; the 40% headline is a development figure, multi-speaker 15-20 s gains are not significant.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

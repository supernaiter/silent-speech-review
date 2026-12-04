# Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition

Tatulli E, Hueber T. Proc. IEEE ICASSP 2017, pp. 2971–2975. [doi:10.1109/ICASSP.2017.7952701](https://doi.org/10.1109/ICASSP.2017.7952701)

## Verdict

The paper [[1]](#ref-1) changes the image features (M06): CNNs trained on audio-aligned phone labels replace EigenTongue/EigenLips PCA ahead of an unchanged triphone GMM-HMM. This is standard: all 9 prior ultrasound recognizers (confirmed, Appendix) use PCA or DCT, so learned features are new to ultrasound recognition, but the design is the lip CNN-to-HMM pipeline of Noda et al. [[2]](#ref-2) given a second stream and shown on one speaker. The gain over PCA (Table 1) pits phone-supervised features against unsupervised PCA, the weaker standard coding [[3]](#ref-3), scored below the 77.6% the same group reported on the same corpus [[4]](#ref-4). Joint modelling, the named contribution, is not shown: S4 beats S2 by 0.5 points (inference), inside the interval, as the authors concede (Sec. 4). The evaluation (M12) is standard for the lineage, so "only 4% lower" than audio (Abstract) holds for vocalized speech only; silent articulation of this corpus lost 15 points [[4]](#ref-4).

## Against the field, component by component

### M06 Processing: learned image features

**Usual approach:** All 9 prior ultrasound recognizers (confirmed, Appendix) code tongue and lip images as PCA or DCT coefficients, about 30 per stream, decoded by GMM-HMMs [[5]](#ref-5), [[4]](#ref-4), [[3]](#ref-3). The paper instead takes features from CNNs trained on frame phone labels, as Noda et al. did on mouth images for isolated words [[2]](#ref-2), its cited precedent (Sec. 1). A multimodal autoencoder on tongue and lip images for synthesis is [concurrent] [[6]](#ref-6).

**State of the art:** No later study in the Appendix population reports phone accuracy on ultrasound plus lips without a language model. The field moved to learned features inside DNN-HMMs scored by word error, 6.17% WER on the Silent Speech Challenge with convolutional autoencoder features and a closed 5k bigram (2019) [[7]](#ref-7); metric and language model differ, so no gap is drawn. Later tongue-and-lip work kept phone-supervised CNN features trained on audio-aligned modal speech and tested them on silent speech [[8]](#ref-8).

CNN features gain 3.1 points with early fusion (77.8% against 74.7%) and 6.8 with middle fusion (79.9% against 73.1%), a 12% and 25% relative cut in phone errors (inference), beyond the interval of about 1.5%. The comparison does not isolate convolution: PCA keeps the eigenvectors carrying 80% of pixel variance (Sec. 3.3), no supervised projection of the PCA or DCT coefficients is tested, and DCT had already beaten PCA by about 5% [[3]](#ref-3). B1 (74.7%) is below the 77.6% of [[4]](#ref-4) for the male speaker of the same 488 sentences and 8-fold split; that study does not count voicing-only confusions and uses 25 EigenLips, while the target uses D = 30 (Sec. 3.3) and states no voicing rule. S3, whose 34-unit fusion layer is the joint feature, is the worst CNN system (75.8%). Verdict: standard; shown once on one speaker, and its joint form is unsupported.

### M12 Evaluation: one speaker, vocalized speech

**Usual approach:** Before the target, 5 of 9 ultrasound recognizers (confirmed, Appendix) test only vocalized speech from one speaker, as [[5]](#ref-5); 4 test silent articulation, including [[9]](#ref-9), [[3]](#ref-3) and [[4]](#ref-4). The target follows the majority: one male French speaker with audio recorded simultaneously (Sec. 3.1), 8-fold cross-validation, phone accuracy without a language model.

**State of the art:** The nearest later phone-level ultrasound result is 28.4% phone error rate (2018) [[10]](#ref-10), from one Hungarian speaker, ultrasound only, with a phone bigram; modality, language and language model differ, so no gap is drawn.

The ASR reaches 84% and S4 80.4% (Table 1), 3.6 points apart (inference) on the vocalized speech that also supplied the phone labels (Sec. 3.1). On this corpus, phone accuracy on VCV items fell from 59.3% vocalized to 44.3% silent with models trained on modal speech [[4]](#ref-4), and isolated-word systems trained on vocalized speech degrade on silent articulation [[9]](#ref-9). The interval reflects phone counts only; no spread over folds or training runs is given (Sec. 3.2). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read French sentences, one speaker | Read sentences | – | standard |
| M02 Training-only supervision | Phone labels from audio forced alignment | Audio-aligned frame labels | – | standard |
| M03 Training and adaptation | 8-fold CV; penalty and weights tuned on training folds | Per-speaker training | – | standard |
| M04 Use-time action | Vocalized speech, audio recorded | Vocalized or silent | – | standard |
| M05 Sensors | Ultrasound 60 fps plus lip camera, helmet | Ultrasound plus lips | – | standard |
| M06 Processing and decoding | CNN features (joint or separate) into triphone GMM-HMM | PCA or DCT into GMM-HMM (confirmed 9) | [[7]](#ref-7) (2019): 6.17% WER, SSC, 5k bigram | standard |
| M07 Lexicon and LM | No lexicon or language model | Phone loop or bigram | – | standard |
| M08 Output | Phone sequence | Phones or words | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Forced-aligned, manually checked transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Phone accuracy, one speaker, interval about 1.5% | One speaker, vocalized test (confirmed 5) | [[10]](#ref-10) (2018): 28.4% PER, ultrasound only, bigram | standard |
| M13 Device and cost | Laboratory helmet; no timing | Laboratory prototype | – | not reported |

## Where the claims outrun the evidence

- "Only 4% lower" than audio (Abstract) and ASR as "the upper bound reachable by a VSR system" (Sec. 3.3) hold for vocalized speech; silent articulation of the same corpus loses 15 points [[4]](#ref-4).
- "A good candidate for a practical VSR system" (Sec. 4) rests on one helmeted speaker (Sec. 3.1) and no timing.
- The title presents the multimodal CNN as the proposal, but S4 and S2 differ inside the interval; the authors say so (Sec. 4, Sec. 5), so the text is honest and the framing overstates.
- CNN structure was kept because it "provides satisfying results" (Sec. 3.2), selection data unnamed; insertion penalty and stream weights are tuned on the training set, whereas [[4]](#ref-4) used 27 held-out sentences.

## What the field needs next

- M06: an LDA projection of PCA and DCT coefficients trained on the same phone labels, to separate convolution from supervision.
- M06 and M12: S2 against S4 on several speakers, e.g. the corpus of [[8]](#ref-8), with repeated runs and a paired per-sentence test.
- M04 and M12: decode the same speaker's silent recordings [[4]](#ref-4); labels for silent data cannot come from simultaneous audio, so label transfer (M02) comes first.

## Questions for the authors

- Were the CNNs and PCA bases retrained inside each fold?
- Which data selected the CNN depth, filter counts and fusion width?
- Does Tp count voicing-only confusions, and which speaker of [[4]](#ref-4) is used?
- Is "∼1.5%" the half-width or full width of the interval?

## Appendix: literature search

- M06 ultrasound-tongue-speech-recognition (published topic table, appended). Inclusion rule: ultrasound tongue recognizers, with or without lip video, that output phones, words or sentences as text and report a recognition score; reviews, synthesis-only, phonetics or clinical studies, classifiers without text output and non-ultrasound studies excluded; versions merged by title; dated against 2017-03 (prior before 2016-09, [concurrent] 2016-09 to 2017-09). Ledger counts: slot-filled 7,345 unique studies (M06); pattern match 38 unique studies. Decisions: 9 prior studies included, 1 [concurrent], 11 [later]; 12 excluded (reviews, synthesis, phonetics, clinical, EMA, classifiers) plus the target. Usual design at the target's time (confirmed): PCA or DCT image features in 9 of 9; learned neural image features in 0 of 9. Read in full: [[4]](#ref-4) (prior), [[2]](#ref-2) (prior), [[3]](#ref-3) (prior), [[7]](#ref-7). Known-item recall 0.67.
- M12 ultrasound-recognition-test-condition. Inclusion rule: the same population and dating, classified by the articulation of the test data and the speakers per model. Ledger counts: slot-filled 6,960 unique studies (M12); pattern match 38 unique studies. Usual design (confirmed, 9 prior studies): vocalized test only 5 (Hueber et al. 2007, 2008, 2009, 2010; Cai et al. 2011, ICPhS); silent articulation tested 4 (Florescu et al. 2010; Cai et al. 2011, Interspeech; Denby et al. 2011; Hueber and Bailly 2016); one speaker per model 8, several speakers 1. Read in full: [[4]](#ref-4), [[5]](#ref-5), [[9]](#ref-9), [[3]](#ref-3) (prior), [[10]](#ref-10). Known-item recall 0.75.

## References

Numbered by first citation. BibTeX in the same order and keys: [feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition.bib](feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Tatulli, E., Hueber, T. “Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition.” *2017 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 2971-2975. doi:[10.1109/ICASSP.2017.7952701](https://doi.org/10.1109/ICASSP.2017.7952701). Target. Title, authors and pages from the paper’s first page (author manuscript with IEEE pagination); DOI from Crossref. [wiki: icassp2017-tatulli-multimodal-cnn-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2017-tatulli-multimodal-cnn-vsr/article.md)
2. <a id="ref-2"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Lipreading using Convolutional Neural Network.” *Proc. Interspeech 2014*, 2014, 1149-1153. doi:[10.21437/Interspeech.2014-293](https://doi.org/10.21437/Interspeech.2014-293). Prior; reference [15] of the target; deciding prior for M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-convolutional-neural-network) [wiki: isca-noda14-cnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14-cnnlip/article.md)
3. <a id="ref-3"></a>Cai, J., Denby, B., Roussel, P., Dreyfus, G., Crevier-Buchman, L. “Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model.” *Proc. Interspeech 2011*, 2011, 1005-1008. doi:[10.21437/Interspeech.2011-410](https://doi.org/10.21437/Interspeech.2011-410). Prior; deciding prior for M06 (DCT versus PCA) and M12 (silent test). [wiki: isca-cai11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11_interspeech/article.md) [wiki: isca-cai11-lightssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11-lightssi/article.md)
4. <a id="ref-4"></a>Hueber, T., Bailly, G. “Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM.” *Computer Speech & Language*, 2016, 36, 274-293. doi:[10.1016/j.csl.2015.03.005](https://doi.org/10.1016/j.csl.2015.03.005). Prior; reference [10] of the target (same corpus and baseline); deciding prior for M06 and M12. DOI from Crossref. [wiki: doi-10.1016-j.csl.2015.09.008](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.09.008/article.md)
5. <a id="ref-5"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a Silent Speech Interface Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Speech Communication*, 2010, 52(4), 288-300. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). Prior; reference [1] of the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)
6. <a id="ref-6"></a>Jaumard-Hakoun, A., Xu, K., Leboullenger, C., Roussel-Ragot, P., Denby, B. “An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging.” *Proc. Interspeech 2016*, 2016, 1467-1471. doi:[10.21437/Interspeech.2016-385](https://doi.org/10.21437/Interspeech.2016-385). Multimodal autoencoder on tongue and lip images for synthesis. [concurrent] [wiki: isca-jaumardhakoun16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jaumardhakoun16_interspeech/article.md)
7. <a id="ref-7"></a>Li, B., Xu, K., Feng, D., Mi, H., Wang, H., Zhu, J. “Denoising Convolutional Autoencoder Based B-mode Ultrasound Tongue Image Feature Extraction.” *arXiv preprint*, 2019. arXiv:[1903.00888](https://arxiv.org/abs/1903.00888). State of the art for ultrasound image features (SSC WER). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/denoising-convolutional-autoencoder-based-b-mode-ultrasound-tongue-image-feature-extraction) [wiki: arxiv-1903.00888](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1903.00888/article.md)
8. <a id="ref-8"></a>Ribeiro, M. S., Eshky, A., Richmond, K., Renals, S. “Silent versus Modal Multi-Speaker Speech Recognition from Ultrasound and Video.” *Proc. Interspeech 2021*, 2021. doi:[10.21437/Interspeech.2021-23](https://doi.org/10.21437/Interspeech.2021-23). arXiv:[2103.00333](https://arxiv.org/abs/2103.00333). Multi-speaker tongue and lip recognition with per-modality bottleneck features. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-versus-modal-multi-speaker-speech-recognition-from-ultrasound-and-video) [wiki: arxiv-2103.00333](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2103.00333/article.md) [wiki: isca-ribeiro21-silentus](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ribeiro21-silentus/article.md) [wiki: isca-ribeiro21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ribeiro21_interspeech/article.md) [wiki: doi-10.21437-interspeech.2021-23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2021-23/article.md)
9. <a id="ref-9"></a>Florescu, V., Crevier-Buchman, L., Denby, B., Hueber, T., Colazo-Simon, A., Pillot-Loiseau, C., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2010*, 2010, 450-453. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). Prior; deciding prior for M12 (silent test). [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md) [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md) [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md)
10. <a id="ref-10"></a>Tóth, L., Gosztolya, G., Grósz, T., Markó, A., Csapó, T. G. “Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces.” *Proc. Interspeech 2018*, 2018, 3172-3176. doi:[10.21437/Interspeech.2018-1078](https://doi.org/10.21437/Interspeech.2018-1078). Nearest later phone-level ultrasound result. [later] [wiki: isca-toth18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth18_interspeech/article.md)

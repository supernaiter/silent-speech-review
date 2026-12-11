# Silent speech recognition using visual cascading fusion of tongue-lip movements based on pre-trained and fine-tuned model

Yu, C., Wang, X., Qian, Z. · EURASIP Journal on Audio, Speech, and Music Processing 2025:16 · 2025 · [doi:10.1186/s13636-025-00403-8](https://doi.org/10.1186/s13636-025-00403-8)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Not stated | Audible (TaL), silent (SSR7000) |  | ✕ Not reported (Speaking mode not given (Sec. 2.3.1).) |
| M02 Teacher signal | Transcripts; HoG cluster targets | Text labels |  | ● Standard (–) |
| M03 Train / calibrate | Masked cluster pre-training on the same corpus | No self-supervised pre-training | 19 of 19 | ● Standard (No run without it.) |
| M04 Use-time act | Not stated | Audible (TaL), silent (SSR7000) |  | ✕ Not reported (Called silent throughout.) |
| M05 Sensing | Ultrasound plus lip video | Ultrasound plus lip video |  | ● Standard (–) |
| M06 Decoding | Frame-level CNN fusion, Transformer, CTC | Per-stream features combined | 17 of 19 | ● Standard (No prior image-level fusion; no control.) |
| M07 Runtime aids | 4-gram LM, text not stated | In-domain bigram (TaL) |  | ✕ Not reported (–) |
| M08 Output | Words; Mandarin unit not stated | Words or phones |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | Prompt transcripts | Prompt transcripts |  | ● Standard (–) |
| M12 Evaluation | Fivefold CV against other protocols | Same test partition |  | ▼ Behind (Swapped baseline values.) |
| M13 Hardware & limits | No runtime reported | Offline |  | ● Standard (–) |

</details>

## Verdict

At publication the headline, 23.34% WER for speaker-dependent tongue-plus-lip recognition on TaL1 (mean of five folds, fold SD 10.13) [[1]](#ref-1), was level with the best earlier result, 25.09% from the TaL corpus paper [[2]](#ref-2): the 1.75-point gap lies inside the standard error of the five-fold mean, about 4.5 points, and crosses split, error pooling, language model and an unstated speaking mode<!--calc-->; no later study reports this condition. Image-level fusion departs from all 19 earlier tongue-plus-lip recognizers, whose one jointly trained network fuses after its fully connected layers [[3]](#ref-3) (Appendix), but is standard: it comes from general image fusion (the paper's ref. 48), with no control. Masked pre-training is standard: it is the AV-HuBERT recipe [[4]](#ref-4), applied after masked modelling of ultrasound tongue images [[5]](#ref-5), with no run without it. Evaluation is behind: every baseline comparison crosses protocols, and the baseline table swaps the TaL tongue and lip values. On held-out TaL80 speakers the system reaches 81.26% WER, against 59.20% for the corpus paper's recognizer under a different speaker split and scoring [[2]](#ref-2).

## Against the field, component by component

### M06 Processing: tongue-lip image fusion

**Usual approach:** 17 of 19 earlier tongue-plus-lip recognizers extract features per stream and then combine them (Appendix), as in [[6]](#ref-6) and [[2]](#ref-2); the paper merges the two image streams in one convolutional network before the encoder (Sec. 2.1).

**State of the art:** in 2021, 25.09% WER on TaL1 speaker-dependent read speech with per-stream DCT features [[2]](#ref-2), level with this paper. With all TaL80 speakers in training the paper reaches 56.76% over utterance folds (Table 6), against 39.79% audible [[7]](#ref-7) and 26.87% voiced in 2023 [[8]](#ref-8) on fixed test sets.

The closest prior fused after the fully connected layers, with a gain over separate networks inside the confidence interval [[3]](#ref-3); the frame-level design follows a general image-fusion network (Sec. 2.1). Here fusion lowers WER from 26.33 (lips) to 23.34, 11.4% relative (Table 5)<!--calc-->; per-stream concatenation gained 34.7% relative over the better single stream in the corpus paper, from a weaker start [[2]](#ref-2)<!--calc-->. No concatenation run under the same encoder isolates the cascade (Sec. 3), and the authors concede that the fused system's advantage over the TaL baseline "is not significant" (Sec. 3.2). Verdict: standard.

### M03 Training: masked pre-training on the target corpus

**Usual approach:** none of the 19 earlier recognizers pre-trains a deep encoder by masked prediction; 4 learn unlabelled image features with autoencoders, as in [[9]](#ref-9) and [[10]](#ref-10) (Appendix). The paper pre-trains a 95-million-parameter Transformer on TaL1 alone (Sec. 2.2, 3.2).

**State of the art:** masked cluster prediction for lip video since 2022 [[4]](#ref-4); masked modelling of ultrasound tongue images for classification in 2024 [[5]](#ref-5).

The claim that pre-training addresses overfitting (Sec. 4) rests on no run without it, only a data-increment curve rising from 27.55 to 31.08 before falling to 23.34 (Table 3). For Mandarin the pre-training pool is the whole corpus (Sec. 3.1), which implies that test-fold inputs enter pre-training unlabelled. Verdict: standard.

### M12 Evaluation: comparisons across protocols

**Usual approach:** earlier recognizers on these corpora score on the test partition of the number they compare with: [[9]](#ref-9) and [[11]](#ref-11) on the Silent Speech Challenge sentences, [[12]](#ref-12) on the same 100, [[8]](#ref-8) on the test sets of [[7]](#ref-7).

**State of the art:** 25.09% on TaL1 in 2021 [[2]](#ref-2); 37.6% on the fixed SSR7000 test in 2022 [[12]](#ref-12).

The paper averages WER over five folds (Sec. 2.3.2); the TaL baseline leaves one session out, pools errors and uses an in-domain bigram [[2]](#ref-2); SSR7000 tests 100 sentences unseen in training [[12]](#ref-12). The 4-gram model's text is not given (Sec. 2.2). This undoes "improved based on all modalities" (Sec. 4) for the fused TaL1 and SSR7000 rows. Verdict: behind: four earlier recognizers on these corpora report on a fixed partition, and the strongest match, [[12]](#ref-12), shares the paper's SSR7000 data.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Not stated | Audible (TaL), silent (SSR7000) | – | not reported |
| M02 Training-only supervision | Transcripts; HoG cluster targets | Text labels | – | standard |
| M03 Training and adaptation | Masked cluster pre-training on the same corpus | No self-supervised pre-training (19) | – | standard |
| M04 Use-time action | Not stated | Audible (TaL), silent (SSR7000) | – | not reported |
| M05 Sensors | Ultrasound plus lip video | Ultrasound plus lip video | – | standard |
| M06 Processing and decoding | Frame-level CNN fusion, Transformer, CTC | Per-stream features combined (17) | 25.09% WER, TaL1, 2021 [[2]](#ref-2) | standard |
| M07 Lexicon and LM | 4-gram LM, text not stated | In-domain bigram (TaL) | – | not reported |
| M08 Output | Words; Mandarin unit not stated | Words or phones | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompt transcripts | Prompt transcripts | – | standard |
| M12 Evaluation | Fivefold CV against other protocols | Same test partition | – | behind |
| M13 Device and cost | No runtime reported | Offline | – | standard |

## Where the claims outrun the evidence

- Table 5 gives the TaL baseline as Lips 38.41 and Tongue 51.57; the source has Tongue 38.41 and Lips 51.57 [[2]](#ref-2), so the stated lip and tongue gains of 12.08 and 20.64 are 25.24 and 7.48<!--calc-->. The described baseline, bottleneck features with fMLLR (Sec. 2.3.3), is [[7]](#ref-7), whose TaL1 modal WER is 29.59.
- "Decreases 5.67%" for SSR7000 matches no pair in Table 5 (37.60 minus 29.10 is 8.50), and the Mandarin gains of 3.99 and 15.9 are assigned to tongue and lips in reverse<!--calc-->.
- "Speaker-independent performance" rests on a training-set p value (Sec. 3.3), while held-out speakers give 81.26% (Table 6); the authors concede overfitting limits it (Sec. 4).
- A 47.04% tone error over five tones (Table 9) is called effective (Sec. 3.5) without a tone-frequency baseline; Mandarin WER is said to show "no significant variation" with data (Sec. 3.1) while Table 4 falls from 75.01 to 50.23.

## What the field needs next

- M06: the same encoder with concatenated and cascaded streams on TaL1 leave-one-session-out with the corpus bigram.
- M03: runs with and without masked pre-training, test folds excluded from the pool, then pre-training on unlabelled TaL80.
- M04: the TaL silent prompts and the fixed SSR7000 test, since the TaL baseline used audible prompts only [[2]](#ref-2).

## Questions for the authors

- Which TaL1 sessions and prompt types make up the 1018 utterances?
- Do the pre-training pools include test-fold utterances, and what text trains the 4-gram model?
- Which SSR7000 split was used, and what unit does the Mandarin error count?

## Appendix: literature search

Chronology: prior = first public before 2024-10 (target first public 2025-04); [concurrent] = 2024-10 to 2025-10; [later] = after 2025-10. Versions are merged by title; same-group papers count separately.

- M06 tongue-lip-image-fusion-for-recognition. Inclusion rule: text recognition from ultrasound tongue images together with lip video, silent or audible, with a recognition score; ultrasound-only or lips-only recognizers, synthesis without its own recognition score, enhancement, synchronisation, tracking, phonetics and reviews excluded. Slot-filled 7,345 unique studies; keyword matches 65 unique studies (main text, 318 further keyword-only records); an include or exclude decision on every candidate leaves 19 prior studies, two of them added from the ultrasound recognition topic table ([[10]](#ref-10); [[13]](#ref-13), no source text). Fusion, checked in each method section: per-stream features combined 17 ([[14]](#ref-14), [[15]](#ref-15), [[16]](#ref-16), [[17]](#ref-17), [[6]](#ref-6), [[18]](#ref-18), [[19]](#ref-19), [[20]](#ref-20), [[21]](#ref-21), [[22]](#ref-22), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), [[2]](#ref-2), [[7]](#ref-7), [[12]](#ref-12), [[8]](#ref-8)); jointly learned fusion layer 1 ([[3]](#ref-3)); not resolved 1 ([[13]](#ref-13)). [Concurrent] 0, [later] 0. The target cites 6 of the 19. Same-group prior excluded (audio plus lips, no tongue): [[23]](#ref-23). Read in full: target; read at the matching passage: [[3]](#ref-3), [[12]](#ref-12), [[8]](#ref-8), [[2]](#ref-2), [[7]](#ref-7). Known-item recall 1.0 (6 of 6 seeds).
- M03 ultrasound-tongue-self-supervised-pretraining. Inclusion rule: self-supervised pre-training (masked prediction or masked reconstruction, contrastive or clustering targets) on unlabelled ultrasound tongue images before supervised fine-tuning for a speech or articulation task; synchronisation as the end task, paired lip-to-tongue prediction, augmentation-only masking and natural-image encoders excluded. Slot-filled 1,526 unique studies; keyword matches 9 unique studies plus 7 keyword-only records; 1 prior study included ([[5]](#ref-5), masked image modelling for tongue-image classification). Excluded: [[24]](#ref-24), representation learning on unlabelled tongue images without fine-tuning. Unsupervised autoencoder features among the 19 M06 studies: 4. Read at the matching passage: [[5]](#ref-5), [[10]](#ref-10), [[4]](#ref-4). Known-item recall 1.0 (1 of 1 seed).
- M12: deciding comparisons read at the matching passage in [[2]](#ref-2), [[12]](#ref-12), [[8]](#ref-8), [[9]](#ref-9), [[11]](#ref-11).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yu, C., Wang, X., Qian, Z. “Silent speech recognition using visual cascading fusion of tongue-lip movements based on pre-trained and fine-tuned model.” *EURASIP Journal on Audio, Speech, and Music Processing*, 2025, 2025(16). doi:[10.1186/s13636-025-00403-8](https://doi.org/10.1186/s13636-025-00403-8). Target. [wiki: doi-10.1186-s13636-025-00403-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1186-s13636-025-00403-8/article.md)
2. <a id="ref-2"></a>Ribeiro, M. S., Sanger, J., Zhang, J., Eshky, A., Wrench, A., Richmond, K., et al. “TaL: A Synchronised Multi-Speaker Corpus of Ultrasound Tongue Imaging, Audio, and Lip Videos.” *Proc. IEEE Spoken Language Technology Workshop (SLT 2021)*, 2021. doi:[10.1109/SLT48900.2021.9383619](https://doi.org/10.1109/SLT48900.2021.9383619). arXiv:[2011.09804](https://arxiv.org/abs/2011.09804). [wiki: arxiv-2011.09804](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.09804/article.md) [wiki: doi-10.1109-slt48900.2021.9383619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-slt48900.2021.9383619/article.md)
3. <a id="ref-3"></a>Tatulli, E., Hueber, T. “Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017. doi:[10.1109/ICASSP.2017.7952701](https://doi.org/10.1109/ICASSP.2017.7952701). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition) [wiki: icassp2017-tatulli-multimodal-cnn-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2017-tatulli-multimodal-cnn-vsr/article.md)
4. <a id="ref-4"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
5. <a id="ref-5"></a>Xu, K., You, K., Zhu, B., Feng, M., Feng, D., Yang, C. “Masked Modeling-Based Ultrasound Image Classification via Self-Supervised Learning.” *IEEE Open Journal of Engineering in Medicine and Biology*, 2024, 5, 226-237. doi:[10.1109/OJEMB.2024.3374966](https://doi.org/10.1109/OJEMB.2024.3374966). [wiki: doi-10.1109-ojemb.2024.3374966](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-ojemb.2024.3374966/article.md)
6. <a id="ref-6"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips.” *Speech Communication*, 2010, 52(4), 288-300. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)
7. <a id="ref-7"></a>Ribeiro, M. S., Eshky, A., Richmond, K., Renals, S. “Silent versus Modal Multi-Speaker Speech Recognition from Ultrasound and Video.” *Proc. Interspeech 2021*, 2021. doi:[10.21437/Interspeech.2021-23](https://doi.org/10.21437/Interspeech.2021-23). arXiv:[2103.00333](https://arxiv.org/abs/2103.00333). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-versus-modal-multi-speaker-speech-recognition-from-ultrasound-and-video) [wiki: arxiv-2103.00333](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2103.00333/article.md) [wiki: doi-10.21437-interspeech.2021-23](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2021-23/article.md) [wiki: isca-ribeiro21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ribeiro21_interspeech/article.md) [wiki: isca-ribeiro21-silentus](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ribeiro21-silentus/article.md)
8. <a id="ref-8"></a>Beeson, R., Richmond, K. “Silent Speech Recognition with Articulator Positions Estimated from Tongue Ultrasound and Lip Video.” *Proc. Interspeech 2023*, 2023, 1149–1153. doi:[10.21437/Interspeech.2023-1966](https://doi.org/10.21437/Interspeech.2023-1966). [wiki: isca-beeson23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-beeson23_interspeech/article.md) [wiki: isca-beeson23-articssr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-beeson23-articssr/article.md) [wiki: doi-10.21437-interspeech.2023-1966](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2023-1966/article.md)
9. <a id="ref-9"></a>Ji, Y., Liu, L., Wang, H., Liu, Z., Niu, Z., Denby, B. “Updating the Silent Speech Challenge benchmark with deep learning.” *Speech Communication*, 2018, 98, 42–50. doi:[10.1016/j.specom.2018.02.002](https://doi.org/10.1016/j.specom.2018.02.002). arXiv:[1709.06818](https://arxiv.org/abs/1709.06818). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/updating-the-silent-speech-challenge-benchmark-with-deep-learning) [wiki: arxiv-1709.06818](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.06818/article.md) [wiki: doi-10.1016-j.specom.2018.02.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2018.02.002/article.md)
10. <a id="ref-10"></a>Li, B., Xu, K., Feng, D., Mi, H., Wang, H., Zhu, J. “Denoising Convolutional Autoencoder Based B-mode Ultrasound Tongue Image Feature Extraction.” *Proc. IEEE ICASSP 2019*, 2019, 7130–7134. doi:[10.1109/ICASSP.2019.8682806](https://doi.org/10.1109/ICASSP.2019.8682806). arXiv:[1903.00888](https://arxiv.org/abs/1903.00888). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/denoising-convolutional-autoencoder-based-b-mode-ultrasound-tongue-image-feature-extraction) [wiki: arxiv-1903.00888](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1903.00888/article.md)
11. <a id="ref-11"></a>Kimura, N., Su, Z., Saeki, T. “End-to-End Deep Learning Speech Recognition Model for Silent Speech Challenge.” *Proc. Interspeech 2020 (Show and Tell)*, 2020. <https://www.isca-archive.org/interspeech_2020/kimura20_interspeech.html> [wiki: isca-kimura20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kimura20_interspeech/article.md) [wiki: isca-kimura20-sschallenge](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kimura20-sschallenge/article.md)
12. <a id="ref-12"></a>Kimura, N., Su, Z., Saeki, T., Rekimoto, J. “SSR7000: A Synchronized Corpus of Ultrasound Tongue Imaging for End-to-End Silent Speech Recognition.” *Proceedings of the 13th Conference on Language Resources and Evaluation (LREC 2022)*, 2022, 6866–6873. <https://aclanthology.org/2022.lrec-1.741> [wiki: doi-10.63317-2b659u3p6oeh](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.63317-2b659u3p6oeh/article.md) [wiki: lrec22-ssr7000](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/lrec22-ssr7000/article.md)
13. <a id="ref-13"></a>Liu, L., Ji, Y., Wang, H., Denby, B. “Comparison of DCT and autoencoder-based features for DNN-HMM multimodal silent speech recognition.” *Proc. 10th International Symposium on Chinese Spoken Language Processing (ISCSLP 2016)*, 2016. doi:[10.1109/ISCSLP.2016.7918434](https://doi.org/10.1109/ISCSLP.2016.7918434).
14. <a id="ref-14"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Continuous-Speech Phone Recognition from Ultrasound and Optical Images of the Tongue and Lips.” *Proc. Interspeech 2007*, 2007, 658-661. doi:[10.21437/Interspeech.2007-283](https://doi.org/10.21437/Interspeech.2007-283). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/continuous-speech-phone-recognition-from-ultrasound-and-optical-images-of-the-tongue-and-lips) [wiki: isca-hueber07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07_interspeech/article.md) [wiki: isca-hueber07-uscont](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07-uscont/article.md) [wiki: isca-hueber07_ssiphone](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber07_ssiphone/article.md)
15. <a id="ref-15"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface.” *Proc. Interspeech 2008*, 2008, 2032-2035. doi:[10.21437/Interspeech.2008-528](https://doi.org/10.21437/Interspeech.2008-528). [wiki: isca-hueber08b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08b_interspeech/article.md) [wiki: isca-hueber08b_phonerec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08b_phonerec/article.md) [wiki: isca-hueber08b-usphone](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08b-usphone/article.md)
16. <a id="ref-16"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Towards a Segmental Vocoder Driven by Ultrasound and Optical Images of the Tongue and Lips.” *Proc. Interspeech 2008*, 2008, 2028-2031. doi:[10.21437/interspeech.2008-527](https://doi.org/10.21437/interspeech.2008-527). [wiki: isca-hueber08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_interspeech/article.md) [wiki: isca-hueber08_segvocoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08_segvocoder/article.md)
17. <a id="ref-17"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2009*, 2009, 640-643. doi:[10.21437/Interspeech.2009-226](https://doi.org/10.21437/Interspeech.2009-226). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visuo-phonetic-decoding-using-multi-stream-and-context-dependent-models-for-an-ultrasound-based-sile) [wiki: isca-hueber09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_interspeech/article.md) [wiki: isca-hueber09_cdms](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_cdms/article.md) [wiki: isca-hueber09_mshmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_mshmm/article.md)
18. <a id="ref-18"></a>Florescu, V., Crevier-Buchman, L., Denby, B., Hueber, T., Pillot-Loiseau, C., Roussel, P., et al. “Silent vs Vocalized Articulation for a Portable Ultrasound-Based Silent Speech Interface.” *Interspeech*, 2010. doi:[10.21437/Interspeech.2010-195](https://doi.org/10.21437/Interspeech.2010-195). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-vs-vocalized-articulation-for-a-portable-ultrasound-based-silent-speech-interface) [wiki: isca-florescu10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10/article.md) [wiki: isca-florescu10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10_interspeech/article.md) [wiki: isca-florescu10-silentvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-florescu10-silentvocal/article.md)
19. <a id="ref-19"></a>Cai, J., Hueber, T., Denby, B., Benaroya, E., Chollet, G., Roussel, P., et al. “A Visual Speech Recognition System for an Ultrasound-based Silent Speech Interface.” *Proc. 17th International Congress of Phonetic Sciences (ICPhS XVII)*, 2011. <https://www.internationalphoneticassociation.org/icphs-proceedings/ICPhS2011/OnlineProceedings/RegularSession/Cai/Cai.pdf> [wiki: conf-icphs2011-cai-visual-speech-recognition](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/conf-icphs2011-cai-visual-speech-recognition/article.md)
20. <a id="ref-20"></a>Cai, J., Denby, B., Roussel, P., Dreyfus, G., Crevier-Buchman, L. “Recognition and Real Time Performances of a Lightweight Ultrasound Based Silent Speech Interface Employing a Language Model.” *Proc. Interspeech 2011*, 2011, 1005–1008. doi:[10.21437/Interspeech.2011-410](https://doi.org/10.21437/Interspeech.2011-410). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recognition-and-real-time-performances-of-a-lightweight-ultrasound-based-silent-speech-interface) [wiki: isca-cai11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11_interspeech/article.md) [wiki: isca-cai11-lightssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cai11-lightssi/article.md)
21. <a id="ref-21"></a>Denby, B., Cai, J., Hueber, T., Roussel, P., Dreyfus, G., Crevier-Buchman, L., et al. “Towards a Practical Silent Speech Interface Based on Vocal Tract Imaging.” *Proc. 9th International Seminar on Speech Production (ISSP)*, 2011. <https://www.gipsa-lab.grenoble-inp.fr/~thomas.hueber/mes_documents/Denby_et_al_ISSP_2011_Montreal.pdf> [wiki: issp2011-denby-portable-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/issp2011-denby-portable-ssi/article.md)
22. <a id="ref-22"></a>Hueber, T., Bailly, G. “Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM.” *Computer Speech & Language*, 2016, 36, 274–293. doi:[10.1016/j.csl.2015.03.005](https://doi.org/10.1016/j.csl.2015.03.005). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-conversion-of-silent-articulation-into-audible-speech-using-full-covariance-hmm) [wiki: doi-10.1016-j.csl.2015.09.008](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.09.008/article.md)
23. <a id="ref-23"></a>Yu, C., Yu, J., Qian, Z., Tan, Y. “Improvement of Acoustic Models Fused with Lip Visual Information for Low-Resource Speech.” *Sensors*, 2023, 23(4), 2071. doi:[10.3390/s23042071](https://doi.org/10.3390/s23042071). [wiki: doi-10.3390-s23042071](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s23042071/article.md)
24. <a id="ref-24"></a>Wang, H., Roussel, P., Denby, B. “Representation Learning of Tongue Dynamics for a Silent Speech Interface.” *IEICE Transactions on Information and Systems*, 2021, E104.D(12), 2209-2217. doi:[10.1587/transinf.2021EDP7090](https://doi.org/10.1587/transinf.2021EDP7090). [wiki: doi-10.1587-transinf.2021edp7090](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1587-transinf.2021edp7090/article.md)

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
- [`components/M03/ultrasound-tongue-self-supervised-pretraining.csv`](../../components/M03/ultrasound-tongue-self-supervised-pretraining.csv): M03 topic "ultrasound-tongue-self-supervised-pretraining", every candidate paper with its decision (1526 slot-filled, 9 pattern match, usual design in 1, 2 read in full)
- [`components/M06/tongue-lip-image-fusion-for-recognition.csv`](../../components/M06/tongue-lip-image-fusion-for-recognition.csv): M06 topic "tongue-lip-image-fusion-for-recognition", every candidate paper with its decision (7345 slot-filled, 65 pattern match, usual design in 17, 5 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

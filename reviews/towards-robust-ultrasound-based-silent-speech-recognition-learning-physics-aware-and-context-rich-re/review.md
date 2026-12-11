# Towards Robust Ultrasound-based Silent Speech Recognition: Learning Physics-Aware and Context-Rich Representations

Hongyu Wen, Yi Su, Yudong Yang, Siwen Guo, Qisheng Xu, Kele Xu. Interspeech 2026, 7096-7100, 2026. [doi:10.21437/Interspeech.2026-2646](https://doi.org/10.21437/Interspeech.2026-2646)

## Verdict

The headline, 5.97% WER and 2.27% CER on eight held-out UXTD children [[1]](#ref-1), has no shared measure at publication or today: none of the 31 earlier ultrasound recognizers examined reports word recognition on these recordings (Appendix), and the closest same-corpus results are four-class segment accuracies, at best 85.18% on held-out speakers (2024) [[2]](#ref-2). The network (M06) is standard: 3D convolution, a bidirectional GRU and CTC is LipNet's design for lip reading [[3]](#ref-3), used here as the ST-GRU baseline (Table 2), and the gain over it, 12.03% to 5.97% unseen WER, comes from augmentation. The augmentation (M03) is standard too: it combines time masking, used in two earlier ultrasound recognizers (Appendix) [[4]](#ref-4), with spatial shifts and additive noise. The method ranking on held-out children stands, but not a generalization reading: the held-out error is less than half the seen error (Table 1)<!--calc-->, the reverse of earlier UXTD studies (Appendix), and test prompts recur across children (Fig. 3).

## Against the field, component by component

### M06 Recognition network: 3D convolution, bidirectional GRU and CTC

**Usual approach:** 17 of 25 earlier ultrasound recognizers decode with hidden Markov models (Appendix); others are frame classifiers [[5]](#ref-5), a 3D-CNN symbol classifier [[6]](#ref-6) and three CTC models [[4]](#ref-4).

**State of the art:** no comparable word-level result exists (2026); the corpus's best held-out figure, 85.18% segment accuracy [[2]](#ref-2), is another task.

The same stack is LipNet's (lip reading, 2016) [[3]](#ref-3); none of the 25 ultrasound recognizers used it (Appendix), so the paper transfers a design rather than introducing one. The measured gain, Case 1 against ST-GRU (46.31% to 12.03% unseen WER), belongs to that design. Verdict: standard.

### M03 Training: shift, noise and time-masking augmentation

**Usual approach:** 21 of 25 earlier ultrasound recognizers state no input augmentation; three augment it: Kimura et al. 2020 and 2022 with time masks on feature sequences [[4]](#ref-4), and Xu et al. 2024 with crop and flip in pre-training [[2]](#ref-2); Xu et al. 2017, outside the count, also used augmentation [[7]](#ref-7). Shift, additive noise and time masking on raw frames appear together in none of the 25 (Appendix).

**State of the art:** no word-level result to compare (2026); the nearest augmentation comparison, for synthesis, found no large differences (2023) [[8]](#ref-8).

This component carries the result: with data and network matched, augmentation lowers unseen WER from 12.03% to 5.97% and overlap WER from 26.10% to 15.95% (Table 2) [[1]](#ref-1). The per-operation ablation is left to supplementary material (Sec. 4.2). Time masking and cropping had ultrasound precedents; additive Gaussian noise had none among the 25 (Appendix). Verdict: standard, a combination of known operations.

### M12 Evaluation: an unseen-speaker split easier than the seen one

**Usual approach:** the three earlier UXTD recognizers with source text report seen- and held-out-speaker results, two finding held-out speakers clearly harder, 74.81% against 67.00% [[5]](#ref-5) and 92.12% against 82.32% [[9]](#ref-9), one by 0.67 points [[2]](#ref-2)<!--calc-->. Ribeiro et al. cross-validate over all speakers; the paper draws eight test speakers once and names none (Sec. 3.1).

**State of the art:** as for M06, no word-level figure exists (2026).

The model scores 15.95% WER on seen and 5.97% on unseen speakers, ST-GRU 26.10% and 12.03%; only Case 1 and ST-Transformer follow the field's direction (Tables 1-2) [[1]](#ref-1). Prompts recur across children (Figs. 2-3), so held-out children say prompts that also occur in training<!--calc-->. The ranking stands; reading the larger unseen gain, 50.4% against 36.5% (Sec. 4.1), as extra evidence of generalization does not. Verdict: standard for the protocol; the reversal is a finding.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Children saying UXTD Type-A word prompts, some multi-word | Read or prompted speech | – | standard |
| M02 Training-only supervision | UXTD word transcripts as CTC targets | Human transcripts | – | standard |
| M03 Training and adaptation | CTC training with random shifts, additive Gaussian noise and temporal masking | No input augmentation stated, among 25 earlier ultrasound recognizers (21) | – | standard |
| M04 Use-time action | Voiced therapy-session speech; no silent test | Voiced articulation | – | standard |
| M05 Sensors | Midsagittal tongue ultrasound, about 121.5 fps, resized to 64 x 128 | Midsagittal ultrasound tongue images | – | standard |
| M06 Processing and decoding | k-means downsampling; 3D CNN, bidirectional GRU, CTC (its ST-GRU baseline) | HMM decoding of image features, among 25 earlier ultrasound recognizers (17) | – | standard |
| M07 Lexicon and LM | Decoding not stated | – | – | not reported |
| M08 Output | Word text via character CTC | Phones, words or segment classes | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | UXTD word annotations | Corpus transcripts | – | standard |
| M12 Evaluation | WER/CER on 8 random held-out children and on 10% of each child's utterances | Held-out speakers harder than seen, among 3 earlier UXTD recognizers (one by 0.67 points) (3) | – | standard |
| M13 Device and cost | One GPU; no size or runtime | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- **Unmatched baselines.** The 50.4% unseen reduction is against ST-GRU, which Table 2 marks as unaugmented, despite "the same experimental settings" (Sec. 3.3); whether ST-LSTM, the 36.5% reference, was augmented is not stated.
- **A weak baseline.** ST-Transformer's 92.50% unseen WER, worse than the unaugmented 2D-CNN model's 46.31% (Tables 1-2), cannot show that gains "do not depend on increasing model capacity" (Sec. 4.1).
- **Physics.** Speckle is multiplicative [[7]](#ref-7); Eq. 3 adds Gaussian noise. Probe re-mounting degrades models [[10]](#ref-10); no such data is tested.
- **One sample.** The cosine-similarity rise from 0.7697 to 0.9630 rests on the Figure 2 pair; other cases are in supplementary material (Sec. 4.3).
- **Silent speech.** UXTD holds "ultrasound and acoustic data" of therapy sessions (Sec. 3.1, cited corpus); no silent articulation is tested.

## What the field needs next

- M12: cross-validation over all 58 children, repeated runs, and held-out prompts unseen in training.
- M03: augmentation for every baseline, a per-operation ablation, multiplicative speckle, and cross-session test data.
- M06: the unablated k-means downsampling (Sec. 4.2) against uniform subsampling.
- M04: a silent-articulation test.

## Questions for the authors

- How many runs stand behind each cell of Tables 1-2?
- Which eight children form the unseen test set, and do their prompts occur in training?
- Were ST-LSTM and ST-Transformer trained with the augmentation?

## Appendix: literature search

- **M06 ultrasound-recognizer-network-design.** Inclusion rule: recognizers that map ultrasound tongue images, with or without lip video, to linguistic units (phonetic-segment classes, phones, words or sentences) and report a recognition score, first public before 2026-03 (prior to the target's 2026-09; [concurrent] 2026-03 to 2027-03); synthesis-only studies, contour tracking, phonetics, speaker or voice-activity classification, ultrasonic echo sensing, studies whose test input is audio, and reviews excluded; versions merged by title; each study labelled from its method passage. Keyword matches: 109 unique studies (slot-filled 7,345). Population: 31 prior recognizers, 25 with source text: GMM-HMM 11, DNN-HMM 6, dynamic time warping 1, single-frame classifiers 3, 3D-CNN frame-block classifier 1, CTC sequence models 3 (Kimura et al. 2020 and 2022, Li et al. 2025); 3D convolution with recurrence and CTC 0. Without source text 6: Liu et al. 2016 (DNN-HMM, from its title), Xu et al. 2017 (CNN classifier), Xiong et al. 2022 and You et al. 2023 (segment classifiers, from their titles), Guo et al. 2024 and Guo et al. 2025 (not determinable). Tier: confirmed (design labels per study). Read in full: [[5]](#ref-5), [[9]](#ref-9), [[2]](#ref-2), [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3). Known-item recall of the keyword matches: 0.33 (1 of 3 records of the two seeds, Ribeiro et al. 2019 and SSR7000; Ribeiro et al. 2019 added to the population).
- **M03 ultrasound-recognizer-input-augmentation.** Inclusion rule: the M06 population, labelled by the training passage for augmentation of the ultrasound input; ultrasound decoders for synthesis named separately. Keyword matches: 109 unique studies (slot-filled 1,526). Augmentation keywords in the main text of the 187 ultrasound-imaging records: 41 studies, none with shift, additive noise and time masking together on a recognizer's raw input. Population: 25 prior recognizers with source text: input augmentation 3 (time warp and time masks on feature sequences: Kimura et al. 2020 and 2022; crop and flip in pre-training: Xu et al. 2024), noise added only to train denoising-autoencoder features 1 (Li et al. 2019), none stated 21; Xu et al. 2017 augmentation used (no source text). Tier: confirmed (design labels per study). Read in full: [[4]](#ref-4), [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8), [[10]](#ref-10). Known-item recall: 1.0 (2 of 2).
- **M12 uxtd-held-out-speaker-gap.** Inclusion rule: recognizers trained and tested on UXTD ultrasound with both seen- and held-out-speaker results, first public before 2026-03. Keyword matches: 18 unique studies (slot-filled 6,960). Population: 5 prior, 3 with source text, held-out result lower in 3 of 3; Xiong et al. 2022 and You et al. 2023 without source text. Tier: confirmed (design labels per study). Read in full: [[5]](#ref-5), [[9]](#ref-9), [[2]](#ref-2). Known-item recall: 1.0 (3 of 3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wen, H., Su, Y., Yang, Y., Guo, S., Xu, Q., Xu, K. “Towards Robust Ultrasound-based Silent Speech Recognition: Learning Physics-Aware and Context-Rich Representations.” *Proc. Interspeech 2026*, 2026, 7096-7100. doi:[10.21437/Interspeech.2026-2646](https://doi.org/10.21437/Interspeech.2026-2646). Target. [wiki: isca-wen26d_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wen26d_interspeech/article.md)
2. <a id="ref-2"></a>Xu, K., You, K., Zhu, B., Feng, M., Feng, D., Yang, C. “Masked Modeling-Based Ultrasound Image Classification via Self-Supervised Learning.” *IEEE Open Journal of Engineering in Medicine and Biology*, 2024, 5, 226-237. doi:[10.1109/OJEMB.2024.3374966](https://doi.org/10.1109/OJEMB.2024.3374966). Prior; first author is the target's last author. UXTD phonetic-segment classification, subject-independent 85.18% (vertical masking). [wiki: doi-10.1109-ojemb.2024.3374966](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-ojemb.2024.3374966/article.md)
3. <a id="ref-3"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; the target's reference [26]. Spatiotemporal convolution, bidirectional GRU and CTC for lip reading. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
4. <a id="ref-4"></a>Kimura, N., Su, Z., Saeki, T., Rekimoto, J. “SSR7000: A Synchronized Corpus of Ultrasound Tongue Imaging for End-to-End Silent Speech Recognition.” *Proceedings of the Thirteenth Language Resources and Evaluation Conference (LREC 2022)*, 2022, 6866-6873. doi:[10.63317/2b659u3p6oeh](https://doi.org/10.63317/2b659u3p6oeh). Prior; the target's reference [1]. Hybrid CTC/attention recognizer with time warp and time masks. [wiki: doi-10.63317-2b659u3p6oeh](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.63317-2b659u3p6oeh/article.md) [wiki: lrec22-ssr7000](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/lrec22-ssr7000/article.md)
5. <a id="ref-5"></a>Ribeiro, M. S., Eshky, A., Richmond, K., Renals, S. “Speaker-independent Classification of Phonetic Segments from Raw Ultrasound in Child Speech.” *Proc. ICASSP 2019*, 2019, 1328-1332. doi:[10.1109/ICASSP.2019.8683564](https://doi.org/10.1109/ICASSP.2019.8683564). arXiv:[1907.01413](https://arxiv.org/abs/1907.01413). Prior; UXTD, 58 children, cross-validated speaker-independent classifiers. [wiki: arxiv-1907.01413](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1907.01413/article.md)
6. <a id="ref-6"></a>Zainkó, C., Tóth, L., Shandiz, A. H., Gosztolya, G., Markó, A., Németh, G., et al. “Adaptation of Tacotron2-based Text-To-Speech for Articulatory-to-Acoustic Mapping using Ultrasound Tongue Imaging.” *11th ISCA Speech Synthesis Workshop (SSW 11)*, 2021, 54-59. doi:[10.21437/SSW.2021-10](https://doi.org/10.21437/SSW.2021-10). arXiv:[2107.12051](https://arxiv.org/abs/2107.12051). Prior; ultrasound-to-symbol 3D-CNN classifier. [wiki: arxiv-2107.12051](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.12051/article.md)
7. <a id="ref-7"></a>Ji, Y., Liu, L., Wang, H., Liu, Z., Niu, Z., Denby, B. “Updating the Silent Speech Challenge benchmark with deep learning.” *Speech Communication*, 2018, 98, 42-50. doi:[10.1016/j.specom.2018.02.002](https://doi.org/10.1016/j.specom.2018.02.002). arXiv:[1709.06818](https://arxiv.org/abs/1709.06818). Prior; describes speckle as multiplicative noise and Xu et al. 2017's augmentation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/updating-the-silent-speech-challenge-benchmark-with-deep-learning) [wiki: doi-10.1016-j.specom.2018.02.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2018.02.002/article.md) [wiki: arxiv-1709.06818](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.06818/article.md)
8. <a id="ref-8"></a>Ibrahimov, I., Gosztolya, G., Csapó, T. G. “Data Augmentation Methods on Ultrasound Tongue Images for Articulation-to-Speech Synthesis.” *12th ISCA Speech Synthesis Workshop (SSW 2023)*, 2023, 230-235. doi:[10.21437/SSW.2023-36](https://doi.org/10.21437/SSW.2023-36). Prior; six augmentations of tongue images for synthesis. [wiki: doi-10.21437-ssw-2023-36](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-ssw-2023-36/article.md)
9. <a id="ref-9"></a>Al Ani, S., Cleland, J., Zoha, A. “Automated Classification of Phonetic Segments in Child Speech Using Raw Ultrasound Imaging.” *Proceedings of the 17th International Joint Conference on Biomedical Engineering Systems and Technologies (BIOSTEC 2024)*, 2024, 326-331. doi:[10.5220/0012592700003657](https://doi.org/10.5220/0012592700003657). arXiv:[2402.17482](https://arxiv.org/abs/2402.17482). Prior; UXTD, 9 children. [wiki: arxiv-2402.17482](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.17482/article.md)
10. <a id="ref-10"></a>Tóth, L., Shandiz, A. H., Gosztolya, G., Csapó, T. G. “Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks.” *Proc. Interspeech 2023*, 2023, 1169-1173. doi:[10.21437/Interspeech.2023-1607](https://doi.org/10.21437/Interspeech.2023-1607). arXiv:[2305.19130](https://arxiv.org/abs/2305.19130). Prior; session and speaker adaptation with a spatial transformer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptation-of-tongue-ultrasound-based-silent-speech-interfaces-using-spatial-transformer-networks) [wiki: isca-toth23-usadapt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth23-usadapt/article.md) [wiki: isca-toth23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth23_interspeech/article.md) [wiki: arxiv-2305.19130](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.19130/article.md)

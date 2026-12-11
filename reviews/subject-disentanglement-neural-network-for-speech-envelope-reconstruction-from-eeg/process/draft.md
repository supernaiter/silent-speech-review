# Subject Disentanglement Neural Network for Speech Envelope Reconstruction from EEG

Zhang L, Liu J. 2024 IEEE International Conference on Bioinformatics and Biomedicine (BIBM), pp. 4002-4005, 2024 (arXiv preprint 2025). [doi:10.1109/BIBM62325.2024.10821973](https://doi.org/10.1109/BIBM62325.2024.10821973) · [arXiv:2501.08693](https://arxiv.org/abs/2501.08693)

## Verdict

At first public (December 2024) SDN-Net [[1]](#ref-1) shared no measure with the best earlier results: its only envelope scores are plotted, on an unstated split of an uncited "Auditory EEG Decoding Dataset" (cross-subject median about 0.169, Fig. 4), while the 2023 challenge winners scored 0.1895 for seen and 0.0976 for unseen subjects on the official test sets, and the best result there today is 0.1992 and 0.1301 [[2]](#ref-2). The subject-identity penalty (M03) is standard: a frozen, pre-trained identity classifier plus a vCLUB mutual-information penalty is the recipe Wu et al. used for cross-speaker lip reading nine months earlier [[3]](#ref-3), and 5 of 12 earlier non-acoustic speech decoders remove identity (Appendix). The decoder (M06) is standard: a pooling encoder with an up-sampling decoder replaces the plain convolutional stacks of all 4 earlier network envelope decoders (Appendix), for a plotted 9% gain over a re-implemented VLAAI<!--calc-->. The cross-subject claim is unsupported (Figs. 3-4): in Fig. 4 MLA-Codec spans 0.100 to 0.200, its inner-subject distribution in Fig. 3 (0.101 to 0.199), not its cross-subject one (0.081 to 0.125). Evaluation (M12) is not reported: subject counts, split and repeated runs are absent (§III).

## Against the field, component by component

### M03 Training: subject identity removed by a mutual-information penalty

**Usual approach:** Of 12 earlier non-acoustic speech decoders, 7 pool speakers without removing identity and 5 remove it: by an adversarial speaker or session classifier [[4]](#ref-4), [[5]](#ref-5), a variational identity split, or mutual-information minimisation [[3]](#ref-3) (Appendix).

**State of the art:** In 2024, the MI penalty lowered word error rate on GRID unseen speakers from 11.13% to 10.21% [[3]](#ref-3), a matched ablation no EEG envelope regressor reports. In EEG, an MI loss separates subject-specific features for attention detection [[6]](#ref-6) [concurrent].

SDN-Net pre-trains the subject classifier and then fixes "its parameters to serve as a subject representation extractor" (§II-C); Wu et al. "freeze the weights of the well-trained speaker identification module" before training with the MI estimators (§2.4) [[3]](#ref-3). The paper does not cite Wu et al. (References). The plotted gain is small: median 0.169 against 0.157 for MLA-Codec alone (Fig. 4), 8% relative<!--calc-->, with no spread across runs. The 99.8% subject accuracy (Table I) shows identity is easy to read from EEG, but no probe shows the penalty removes it from the envelope. Verdict: standard; none of the 4 earlier network envelope decoders removes identity (Appendix), but the device transfers from lip reading and is shown once here.

### M06 Decoding: pooling encoder with up-sampling decoder

**Usual approach:** All 4 earlier neural-network envelope decoders are convolutional [[7]](#ref-7), [[8]](#ref-8); none down-samples and up-samples in an encoder-decoder (Appendix). MLA-Codec's max-pooling encoder and concatenating up-sampling decoder (§II-A) are the departure.

**State of the art:** 0.1992 for seen subjects on the official 2023 challenge test set (2025) [[2]](#ref-2) [concurrent].

Fig. 2 puts MLA-Codec's mean at about 0.155 against 0.142 for the authors' VLAAI, "consistently outperformed" (§III-A) without a test. Every inner-subject distribution in Figs. 2 and 3 ends at 0.10, although the Fig. 3 axis runs to about 0.07. Verdict: standard.

### M12 Evaluation: inner- and cross-subject tests

**Usual approach:** 2 of the 4 earlier network envelope decoders test subjects unseen in training (Appendix); VLAAI dropped from 0.19 to 0.18 on 26 holdout subjects [[8]](#ref-8).

**State of the art:** 0.1301 on the held-out-subjects set of the 2023 challenge (2025), against 0.0976 for the challenge winners [[2]](#ref-2).

MLA-Codec's inner-to-cross drop, 0.155 to 0.106 (Fig. 3), is 32%<!--calc-->, close to the 35% of the best challenge model<!--calc-->, so the gap that motivates the paper (§III-A) is plausible. The conflict is Fig. 4: if it shows cross-subject data, MLA-Codec's cross-subject score rose by about half between two figures<!--calc-->; if not, SDN-Net's lead is not a cross-subject result. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to speech | Listening | – | standard |
| M02 Training-only supervision | Stimulus envelope; subject labels for the classifier | Speech envelope | – | standard |
| M03 Training and adaptation | Pooled model; frozen subject classifier with MI penalty | No identity removal (of 12) (7) | 10.21% WER GRID unseen speakers, 2024 [[3]](#ref-3) | standard |
| M04 Use-time action | Listening only | Listening | – | standard |
| M05 Sensors | 64-channel scalp EEG | Scalp EEG | – | standard |
| M06 Processing and decoding | Pooling encoder, up-sampling decoder (MLA-Codec) | Convolutional, no encoder-decoder (of 4) (4) | 0.1992 r seen subjects, official challenge set, 2025 [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Speech envelope | Speech envelope | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus envelope, Pearson r | Stimulus envelope | – | standard |
| M12 Evaluation | Inner/cross-subject, split not stated | Unseen-subject test (of 4) (2) | 0.1301 r held-out subjects, official challenge set, 2025 [[2]](#ref-2) | not reported |
| M13 Device and cost | Offline GPU study | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- "surpasses recent methods ... for both inner- and cross-subject test sets" (§IV): no inner-subject score of SDN-Net is shown, and Fig. 4 conflicts with Fig. 3.
- No envelope result appears as a number (Figs. 2-4, §III); comparisons have no repeated runs or significance tests.
- Table I (§III-B) gives "Accuracy" 99.8% and "Mean" 97.2% for CTA-MTDNN without defining either column; the DAT, DAN and WGAN baselines (§III-C) carry no citation.

## What the field needs next

- M12: numeric scores on the official 2023 held-out-subjects set with repeated runs, against 0.1301 [[2]](#ref-2).
- M03: MLA-Codec with and without the penalty on one split, plus a subject probe on the reconstruction, as Wu et al. ablate theirs [[3]](#ref-3).
- M06: MLA-Codec against VLAAI at matched receptive field and parameter count.

## Questions for the authors

- How many subjects are in each training and test set?
- Is the MLA-Codec box in Fig. 4 the same model and test set as MLA-Codec (C) in Fig. 3?
- Why does every inner-subject distribution in Figs. 2 and 3 end at 0.10?
- What do the Accuracy and Mean columns of Table I measure?
- What lambda was used, and how many runs lie behind each figure?

## Appendix: literature search

- M03 adversarial-speaker-removal-from-signal-encoder. Inclusion rule: non-acoustic speech decoders whose signal encoder is trained against a speaker, subject or session classifier, including a mutual-information penalty or a variational identity split; talking-face generation and EEG attention classifiers excluded; versions merged. Prior = before 2024-06; [concurrent] 2024-06 to 2025-06; [later] after (target first public 2024-12). Keyword matches: 18 unique studies (main text; 1526 slot-filled). Dated recount: 12 prior, 2 [concurrent], 2 [later] studies plus the target. Prior designs: identity removal 5 of 12 (adversary or gradient reversal 3, variational split 1, mutual-information minimisation against a frozen pre-trained identity classifier 1); none 7 of 12. Outside the rule: [[6]](#ref-6) ([concurrent], EEG attention detection). Read in full: [[3]](#ref-3). Read at the matching passage: [[5]](#ref-5), [[4]](#ref-4).
- M06 eeg-speech-envelope-decoder-architecture. Inclusion rule: neural networks that regress the speech envelope or another continuous speech representation from scalp EEG during listening; linear decoders, CCA, match/mismatch and attention classifiers, encoding models, imagined or produced speech, MEG, fMRI, intracranial recordings, reviews and neurophysiology excluded; versions merged; same window. Keyword matches: 165 unique studies (main text; 7345 slot-filled) over the wider envelope-decoder keyword set, every candidate decided: 4 prior, 5 [concurrent], 5 [later] network regression studies. Prior designs: convolutional 4 of 4; encoder-decoder with pooling and up-sampling 0 of 4; subject-identity removal 0 of 4; test on unseen subjects 2 of 4. Cited by the target and absent from the collection: Thornton et al. 2022 (deep-network envelope decoding), Xu et al. 2022 and Monesi et al. 2020 (its ADD-transformer and LSTM baselines). Read at the matching passage: [[8]](#ref-8), [[2]](#ref-2). Known-item recall 1.0 (1 of 1).
- M12: the M06 population and window; unseen-subject test 2 of 4 prior studies.

## References

Numbered by first citation. BibTeX in the same order and keys: [subject-disentanglement-neural-network-for-speech-envelope-reconstruction-from-eeg.bib](subject-disentanglement-neural-network-for-speech-envelope-reconstruction-from-eeg.bib).

1. <a id="ref-1"></a>Zhang, L., Liu, J. “Subject Disentanglement Neural Network for Speech Envelope Reconstruction from EEG.” *2024 IEEE International Conference on Bioinformatics and Biomedicine (BIBM)*, 2024, 4002-4005. doi:[10.1109/BIBM62325.2024.10821973](https://doi.org/10.1109/BIBM62325.2024.10821973). arXiv:[2501.08693](https://arxiv.org/abs/2501.08693). Target. BIBM 2024 proceedings (2024-12-03); arXiv 2501.08693v1 (2025-01-15) lists two authors, the proceedings add Lei Xie. [wiki: arxiv-2501.08693-sdnnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.08693-sdnnet/article.md)
2. <a id="ref-2"></a>Bollens, L., Accou, B., Van hamme, H., Francart, T. “Contrastive representation learning with transformers for robust auditory EEG decoding.” *Scientific Reports*, 2025, 15, 28744. doi:[10.1038/s41598-025-13646-4](https://doi.org/10.1038/s41598-025-13646-4). Concurrent; preprint Research Square 10.21203/rs.3.rs-5013011/v1 (2024-10); scores the official ICASSP 2023 challenge test sets. [concurrent] [wiki: scirep-13646-eegcontrast](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/scirep-13646-eegcontrast/article.md)
3. <a id="ref-3"></a>Wu, L., Zhang, X., Zhang, Y., Zheng, C., Liu, T., Xie, L., et al. “Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization.” *Proceedings of the 2024 Joint International Conference on Computational Linguistics, Language Resources and Evaluation (LREC-COLING 2024)*, 2024. arXiv:[2403.16071](https://arxiv.org/abs/2403.16071). Prior; not cited by the target. [wiki: arxiv-2403.16071](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.16071/article.md)
4. <a id="ref-4"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Interspeech 2017*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). arXiv:[1708.01565](https://arxiv.org/abs/1708.01565). Prior; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training) [wiki: arxiv-1708.01565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01565/article.md) [wiki: isca-wand17-domainadv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17-domainadv/article.md) [wiki: isca-wand17_dalip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_dalip/article.md) [wiki: isca-wand17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_lipread/article.md)
5. <a id="ref-5"></a>Oneață, D., Stan, A., Cucu, H. “Speaker disentanglement in video-to-speech conversion.” *arXiv preprint*, 2021. arXiv:[2105.09652](https://arxiv.org/abs/2105.09652). Prior; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-disentanglement-in-video-to-speech-conversion) [wiki: arxiv-2105.09652-spkdisent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.09652-spkdisent/article.md)
6. <a id="ref-6"></a>Niu, Z., Chen, J., Wu, X. “Auditory Spatial Attention Detection Based on Feature Disentanglement and Brain Connectivity-Informed Graph Neural Networks.” *Interspeech 2024*, 2024, 887-891. doi:[10.21437/Interspeech.2024-1940](https://doi.org/10.21437/Interspeech.2024-1940). Concurrent; EEG attention detection, outside the counted population. [concurrent] [wiki: isca-niu24c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-niu24c_interspeech/article.md)
7. <a id="ref-7"></a>Ciccarelli, G., Nolan, M., Perricone, J., Calamia, P. T., Haro, S., O'Sullivan, J., et al. “Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods.” *Scientific Reports*, 2019, 9, 11538. doi:[10.1038/s41598-019-47795-0](https://doi.org/10.1038/s41598-019-47795-0). Prior; not cited by the target. [wiki: doi-10.1038-s41598-019-47795-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-019-47795-0/article.md)
8. <a id="ref-8"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13(1), 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Prior; cited by the target and re-implemented as its baseline; first public as bioRxiv preprint 10.1101/2022.09.28.509945. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)

# Silent EEG-Speech Recognition Using Convolutional and Recurrent Neural Network with 85% Accuracy of 9 Words Classification

Vorontsova, Menshikov, Zubov, Orlov, Rikunov, Zvereva, Flitman, Lanikin, Sokolova, Markov, Bernadotte. Sensors 21(20):6744, 2021. [doi:10.3390/s21206744](https://doi.org/10.3390/s21206744)

## Verdict

The paper changes the decoder (M06), a ResNet18 followed by two GRU layers on a hand-assembled 256 × 256 multi-rate EEG tensor, and the training design (M03), a sweep from one to 256 pooled individuals of a 268-participant cohort [[1]](#ref-1). M06 is standard: CNN-plus-recurrent imagined-speech EEG decoding predates it (Appendix), and without a CNN-only or shallow baseline the GRU is untested. M03 is standard: the sweep is the paper's real contribution, but its above-chance 9-class results come from one or two unidentified individuals in single runs. The headline 85% is the one-individual score; with 32 or more individuals, or on unseen people, 9-class accuracy is 10.1–18.91% against 11.1% chance (inference) (Table 4). M12 is behind: no chance level or significance test is given, yet cross-population transfer is declared confirmed on 51.4–52.3% binary accuracy (Table 4, Sec. 5).

## Against the field, component by component

### M06 Processing: CNN followed by a recurrent layer

**Usual approach:** before 2021-04, imagined-speech EEG decoders mostly used hand-crafted features with a shallow classifier (10 of 15 prior studies, pattern match, unique studies, Appendix); CNNs appear in 4, recurrent layers in 2.

**State of the art:** in 2025, 8 inner-speech words reached 82.4% with leave-one-subject-out testing over 4 participants [[2]](#ref-2) [later]; the best five-word Track 3 result, reported in 2022, is 82.6% [[3]](#ref-3) [later]. The target's 84.51% (9 classes) is a within-person test of one individual, not comparable to these.

CNN followed by a recurrent layer in the study's own decoder appears in 1 of the 15 prior studies (Appendix): Saha et al. ablated it on KARA ONE, CNN alone 64.48% against CNN+LSTM 65.89% averaged over five binary tasks (Table 2) [[4]](#ref-4). The target compares only four deep backbones (Sec. 3.2), so neither the GRU nor the tensor is shown to add anything. Verdict: standard.

### M03 Training: one individual versus pooled individuals

**Usual approach:** per-subject training and testing with no held-out-subject test (9 of 15 prior studies, pattern match, unique studies, Appendix). The paper sweeps 1, 2, 32 and 256 training individuals and tests on unseen people (Sec. 2.8).

**State of the art:** in 2026, with 15 subjects and five classes, zero-shot leave-one-subject-out transfer is at chance and 60 calibration trials per class bring 53.71% [[5]](#ref-5) [later]. The target sits at that floor, with no calibration arm.

The sweep is negative for pooling: the 9-class limited-group test falls from 84.51% (one individual) and 82.34% (two) to 18.91% (32) and 13.39% (256), a 71.12-point (84% relative) drop (inference) (Table 4). The individual behind 84.51% is unnamed, its selection unstated, and no spread over individuals or seeds is given (Table 4). Verdict: standard.

### M12 Evaluation: chance reference and transfer claim

**Usual approach:** a chance level or above-chance term appears in 8 of 15 prior studies (pattern match, unique studies, Appendix); permutation nulls in 0.

**State of the art:** in 2026, held-out-subject decoding is reported against an explicit chance floor, which it fails without calibration [[5]](#ref-5) [later].

The target calls 51.4–52.3% out-of-sample binary accuracy (Table 4; 53% in Sec. 3.2) "better than random" with no test count, class balance or test. Three read priors gave a binomial chance bound [[6]](#ref-6), tests against chance [[7]](#ref-7), and a 57.8% upper 95% limit of binary chance for that study's test size [[8]](#ref-8). Such bounds need the test count, which the target omits (Sec. 2.8), so its binary transfer result is indistinguishable from chance. Verdict: behind, against the best comparable work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued silent reproduction, no user training | Prompted imagery | – | standard |
| M02 Training-only supervision | Prompt labels: 8 commands plus pseudoword | Class labels from prompts | – | standard |
| M03 Training and adaptation | Sweep over 1 to 256 individuals; split unit unstated | Per-subject only; of 15 prior (pattern match 9) | 15 subjects, LOSO: zero-shot at chance; 53.71% after calibration [[5]](#ref-5) [later] | standard |
| M04 Use-time action | Cued single-word silent speech, offline | Cued imagined speech | – | standard |
| M05 Sensors | 40-channel wet EEG, 268 participants | Scalp EEG | – | standard |
| M06 Processing and decoding | ResNet18 + 2 GRU on a 256 × 256 tensor | Shallow classifier; of 15 prior (pattern match 10) | 8 words, 4 participants, LOSO: 82.4% [[2]](#ref-2) [later] | standard |
| M07 Lexicon and LM | None (closed set, Softmax) | No lexicon | – | standard |
| M08 Output | Class labels | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompt identity, light-sensor onset mark | Prompt identity as reference | – | standard |
| M12 Evaluation | No chance level or test | Chance term; of 15 prior (pattern match 8) | Zero-shot held-out-subject at chance [[5]](#ref-5) [later] | behind |
| M13 Device and cost | Offline, healthy adults | Offline | – | not applicable |

## Where the claims outrun the evidence

- "85% accuracy" in the title is one person's limited-data test (Table 4: 84.51%). Binary accuracy is 90.43% (Sec. 3.2), 88% (Abstract) and 87.9% (Sec. 4), but at most 89.5% in Table 4.
- Hypothesis 1 is declared confirmed (Sec. 5), though the authors call out-of-sample binary accuracy "not impressive" and the one-individual network "almost the same as chance" on new people (Sec. 4); out-of-sample 9-class accuracy is 10.1–13.15% (Table 4).
- The 70/20/10 split (Sec. 2.8) does not name its unit. Inputs are 2048-sample (about 4 s) windows (Sec. 2.7) against 5 s trials (Sec. 2.1); windows split at random would put neighbours on both sides (inference).
- At cardinality 32 the binary test score (89.5%) exceeds training (70%) by 19.5 points (Table 4), pointing to a very small test set (inference).
- The cohort is 270 in the Abstract, 268 in Sec. 2.1; no data or code release is stated.

## What the field needs next

- M03: train the one-individual model for every participant and report the distribution; add a calibration arm (pooled pre-training plus a few labelled trials of the new person), the design that lifts held-out subjects above chance [[5]](#ref-5).
- M06: ablate the GRU and the 256 × 256 tensor against CNN-only and shallow baselines on the same splits, as [[4]](#ref-4) did.
- M12: per-class test counts, a chance bound and seeds for every Table 4 cell; split by session.

## Questions for the authors

- Which participant forms the cardinality-1 sample, how was it chosen, and what is the spread over participants?
- Were splits over trials, windows or sessions; are windows aligned to word onsets?
- How many test windows per class enter each Table 4 cell, and which word pair is binary?
- Which data selected ResNet18 + 2GRU?

## Appendix: literature search

Target first public 2021-10; [concurrent] window 2021-04 to 2022-04. One population for all three topics: imagined, covert or inner speech closed-set decoders from scalp EEG, drawn from the ledger pattern population (167 unique studies), first public before 2021-04, plus two prior studies named by the published tables; reviews, synthetic data, non-decoders and intracranial recordings excluded; the three Saha et al. 2019 reports count once. Result: 15 prior unique studies. Full-text counts are pattern match (body text, upper bounds, categories overlap).

- M06, cnn-recurrent-hybrid-imagined-speech-eeg. Inclusion rule: decoders classifying imagined speech from scalp EEG into a closed set; design compared is CNN followed by a recurrent layer versus CNN-only, recurrent-only or a shallow classifier. Ledger: slot-filled 7,345, pattern match 167 unique studies. At target time: shallow classifier 10, CNN 4, recurrent 2, CNN followed by a recurrent layer in the study's own decoder 1 (Saha et al. lineage), of 15. [Concurrent]: a 1D CNN-LSTM (2022-03) and Kumar and Scheme 2021 (named by citation). Read in full: [[4]](#ref-4), [[9]](#ref-9), [[2]](#ref-2), [[3]](#ref-3). Known-item recall 0.33.
- M03, imagined-speech-eeg-cross-subject-calibration. Inclusion rule: same population; design compared is per-subject-only training and testing versus pooled training with held-out-subject testing or calibration. Ledger: slot-filled 1,526, pattern match 141 unique studies. At target time: held-out-subject term 6, no held-out-subject term 9, of 15. Read in full: [[5]](#ref-5). Known-item recall 1.0.
- M12, imagined-speech-eeg-chance-reference. Inclusion rule: same population; design compared is a stated chance level or above-chance test, or a permutation null. Ledger: slot-filled 6,960, pattern match 167 unique studies. At target time: chance term 8, no chance term 7, permutation null 0, of 15. Read in full: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5). Known-item recall 0.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [silent-eeg-speech-recognition-using-convolutional-and-recurrent-neural-network.bib](silent-eeg-speech-recognition-using-convolutional-and-recurrent-neural-network.bib).

1. <a id="ref-1"></a>Vorontsova, D., Menshikov, I., Zubov, A., Orlov, K., Rikunov, P., Zvereva, E., et al. “Silent EEG-Speech Recognition Using Convolutional and Recurrent Neural Network with 85% Accuracy of 9 Words Classification.” *Sensors*, 2021, 21(20), 6744. doi:[10.3390/s21206744](https://doi.org/10.3390/s21206744). Target. [wiki: pmc-8541074-silentcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8541074-silentcnn/article.md) [wiki: doi-10.3390-s21206744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21206744/article.md)
2. <a id="ref-2"></a>Milyani, A. H., Attar, E. T. “Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data.” *Frontiers in Human Neuroscience*, 2025, 19, 1668935. doi:[10.3389/fnhum.2025.1668935](https://doi.org/10.3389/fnhum.2025.1668935). Later; state of the art for M06 (8 words, LOSO). [later] [wiki: doi-10.3389-fnhum.2025.1668935](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2025.1668935/article.md)
3. <a id="ref-3"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International brain-computer interface competition: A review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Later; best five-class Track 3 result (M06). [later] [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md) [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md)
4. <a id="ref-4"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; deciding prior for M06 (CNN-only versus CNN+LSTM ablation). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md)
5. <a id="ref-5"></a>Belfrouh, S., Errattahi, R., Salmam, F. Z. “Rapid Calibration for Cross-Subject Imagined Speech Decoding Toward Restoring Communication.” *Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026. doi:[10.21437/Odyssey.2026-21](https://doi.org/10.21437/Odyssey.2026-21). Later; state of the art for M03 and M12. [later] [wiki: isca-belfrouh26_odyssey](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-belfrouh26_odyssey/article.md) [wiki: isca-belfrouh26-xcalib](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-belfrouh26-xcalib/article.md)
6. <a id="ref-6"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; deciding prior for M12 (binomial chance bound). [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
7. <a id="ref-7"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; deciding prior for M12 (accuracies tested against chance). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
8. <a id="ref-8"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior; deciding prior for M12 (confidence bound of chance). [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
9. <a id="ref-9"></a>Lee, B., Lee, D., Kwon, B., Jeong, J., Lee, S. “Speech Imagery Classification using Length-Wise Training based on Deep Learning.” *arXiv preprint*, 2020. arXiv:[2012.03632](https://arxiv.org/abs/2012.03632). Prior; CNN decoder on the five-word Track 3 data (M06). [wiki: arxiv-2012.03632](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.03632/article.md)

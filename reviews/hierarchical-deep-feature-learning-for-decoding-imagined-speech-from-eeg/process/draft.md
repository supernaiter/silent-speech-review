# Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG

Pramit Saha, Sidney Fels. AAAI-19 student abstract, 2019 (first public April 2019). [arXiv:1904.04352](https://arxiv.org/abs/1904.04352) · [doi:10.1609/aaai.v33i01.330110019](https://doi.org/10.1609/aaai.v33i01.330110019)

## Verdict

The paper changes the decoder (M06): parallel CNN and LSTM branches on a channel cross-covariance input, then an autoencoder and a fully connected classifier, trained stage by stage [[1]](#ref-1). None of the 14 prior decoders in the setting runs a deep network (Appendix), but the covariance input is the baseline's own descriptor [[2]](#ref-2), parallel convolutional-recurrent EEG networks already existed outside speech [[3]](#ref-3), and no stage is ablated, so the design is standard. Evaluation (M12) is behind the best comparable work [[2]](#ref-2): one 80/20 split whose 20% is called a validation set, with no spread or chance reference, against baseline values copied from Nguyen et al.'s 10-fold cross-validation. The long-word gain from 66.2% to 80.0% (inference) is a comparison across partitions, not evidence that the hierarchy helps. Later work on the same dataset under per-subject 10-fold cross-validation reports mean kappa 0.78 on long words [[4]](#ref-4), against about 0.60 implied here (inference).

## Against the field, component by component

### M06 Processing: deep hierarchical decoder on channel covariance

**Usual approach:** Hand-crafted features with a shallow classifier: 11 of 14 prior decoders carry a shallow-classifier term and 0 of 14 use a deep network in their own pipeline (pattern match, Appendix). The baseline is of this kind: tangent-space covariance descriptors with a relevance vector machine [[2]](#ref-2).

**State of the art:** Panachakel and Ganesan (2021) [later], same dataset, per-subject 10-fold cross-validation: mean kappa 0.78 ± 0.01 on long words and 0.78 ± 0.06 on vowels [[4]](#ref-4). The paper's six long-word accuracies average 80.0% over two classes, kappa about 0.60, a gap of about 0.18 on unequal protocols (inference); Panachakel and Ganesan call their result comparable to this paper's.

Channel covariance as descriptor appears in 1 of 14 priors, the paper's own baseline (Appendix). The lagged cross-covariance comes with no lag or window values (p. 1), and the same group's [concurrent] ICASSP 2019 paper describes this work as feeding "per-channel 1-D covariance" [[5]](#ref-5), against the 64×64 matrix of Fig. 1. Parallel convolutional and recurrent EEG branches were published in 2018 for motor-intention decoding [[3]](#ref-3) (named by citation). The claim that CNN, RNN and autoencoder each "fail" alone (p. 1) carries no numbers; the lineage's only ablation is in the ICASSP paper on KARA ONE, where CNN+LSTM reaches 60.89–72.76% against 74.57–87.96% for the full mixture on a pooled shuffled split [[5]](#ref-5). The narrow claim of a first deep-learning manifold for words and vowels (p. 1) holds against the 14 priors (Appendix), but Nguyen et al. already decoded all three tasks with one covariance method [[2]](#ref-2). Verdict: standard; absent from the priors, shown on one split per subject, no stage isolated.

### M12 Evaluation: partition, spread and chance

**Usual approach:** Repeated partitions with a chance reference: 10 of 14 priors carry a cross-validation or leave-one-out term and 13 of 14 a chance term (pattern match, upper bounds, Appendix). On this dataset Nguyen et al. ran 10-fold random-partition cross-validation and report per-subject mean ± std with kappa against chance [[2]](#ref-2). The paper uses one 80/20 split, names the 20% a validation set, and reports test accuracy (p. 2).

**State of the art:** Panachakel and Ganesan (2021) [later] keep a 15% validation split inside each training fold of per-subject 10-fold cross-validation and report mean ± std and kappa [[4]](#ref-4); they note that this paper gives no standard deviations.

The Nguyen values in Table 1 for S2 to S9 (70.0, 64.3, 72.0, 64.5, 67.8) equal the 10-fold means of Nguyen et al.'s Table 1(c), and the six-subject mean, 66.2 ± 4.8%, is their Table 2 value [[2]](#ref-2); no rerun on the 80/20 split is described. Per subject the gain runs from 1.7 points (S6) to 26.4 points (S3) (inference), with no spread on the proposed side. Deng et al. bound chance binomially [[6]](#ref-6), Yoshimura et al. test against 33.3% chance [[7]](#ref-7), Min et al. use 10-fold cross-validation [[8]](#ref-8), and Nguyen et al. do both on the same data. Yardstick: best comparable work. Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagery, no user training | Prompted imagery | – | standard |
| M02 Training-only supervision | Class labels; reconstruction-only autoencoder stage | Class labels | – | standard |
| M03 Training and adaptation | Not stated | Per-subject supervised training | – | not reported |
| M04 Use-time action | Cued imagined-speech trials, offline | Cued imagined speech | – | standard |
| M05 Sensors | Scalp EEG; 64×64 covariance (Fig. 1) | Scalp EEG | – | standard |
| M06 Processing and decoding | Covariance → parallel CNN and LSTM → autoencoder → softmax, stage-wise | Shallow classifier; of 14 prior (pattern match 11) | Same dataset, per-subject 10-fold CV: long words kappa 0.78 [[4]](#ref-4) [later] | standard |
| M07 Lexicon and LM | None (closed set) | No lexicon | – | standard |
| M08 Output | Class labels | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompt identity of the dataset | Prompt identity as reference | – | standard |
| M12 Evaluation | One 80/20 split, 20% named validation; no spread or chance | Cross-validation term; of 14 prior (pattern match 10) | Per-subject 10-fold CV, inner validation split, kappa [[4]](#ref-4) [later] | behind |
| M13 Device and cost | Offline analysis | Offline | – | not applicable |

## Where the claims outrun the evidence

- "Around 23.45% improvement" (p. 1) names no comparator or averaging; Table 1 gives 13.8 points, 20.9% relative (inference).
- "Significant improvement" and "reliable and consistent" (p. 2) rest on one split per subject with no test or spread, and two of three tasks only as bars (Fig. 2).
- Table 1 is called test accuracy, but only training and validation sets are defined (p. 2).
- Nguyen et al. cut each trial into three overlapping 2-s epochs [[2]](#ref-2); an epoch-level split would put windows of one trial on both sides (inference).

## What the field needs next

- M12: run the proposed and tangent-space pipelines on identical per-subject trial-level folds, test folds apart from validation data, with mean ± std and kappa for all three tasks.
- M06: ablate the hierarchy under that protocol (CNN, LSTM, concatenation without autoencoder, tangent-space classifier on the same covariance).

## Questions for the authors

- Was the 20% used for architecture, epoch or stopping choices, and is Table 1 measured on it?
- Was the split over trials or epochs, and were models trained per subject or pooled?
- Which lags and windows define the covariance input, and is it a 64×64 matrix or per-channel 1-D covariance?

## Appendix: literature search

Shared setting for all topics: electrophysiological imagined, covert or inner speech decoders (published population of M12 imagined-speech-neural-test-partition-and-artifact-controls), first public before 2018-10 (target first public 2019-04; [concurrent] 2018-10 to 2019-10). 14 prior unique studies, all classified by body-text pattern with reference lists removed. [concurrent]: Jahangiri and Sepulveda (online 2018-12), Dash et al. (2018-12), and the same group's ICASSP 2019 [[5]](#ref-5) and Interspeech 2019 [[9]](#ref-9) papers; no earlier same-group study in the setting. Priors in the target's reference list: Nguyen et al. [[2]](#ref-2), Min et al. [[8]](#ref-8), and DaSalla et al. 2009 (named by citation).

- M06 cnn-recurrent-hybrid-imagined-speech-eeg. Inclusion rule: a deep network decoder (CNN, recurrent, autoencoder or deep belief network) in the study's own pipeline, and a CNN combined with a recurrent network, against hand-crafted features with a shallow classifier; related-work or future-work terms do not count. Ledger: slot-filled 7,345, pattern match 167 unique studies; published usual design 33 of 53. Target time: shallow-classifier term 11 of 14, deep decoder 0 of 14, CNN with recurrent decoder 0 of 14 (pattern match). Excluded as synthetic data: arxiv-1705.07771. Cross-signal prior named by citation: [[3]](#ref-3). Read: [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4). Known-item recall 0.33.
- M06 covariance-tangent-space-features-imagined-speech-eeg. Inclusion rule: a per-trial channel covariance matrix as decoder input or feature descriptor; covariance only inside CSP, LDA or a PCA projection excluded. Ledger: slot-filled 7,345, pattern match 167 unique studies; published usual design 6 of 7. Target time: covariance descriptor 1 of 14 (read: [[2]](#ref-2)). Known-item recall 0.25.
- M12 imagined-speech-eeg-split-repetition-and-selection. Inclusion rule: repeated partitions (k-fold or leave-one-out cross-validation, repeated runs) with a spread against one fixed split; selection data named apart from test data. Ledger: slot-filled 6,960, pattern match 167 unique studies; published usual design 24 of 32. Target time: cross-validation or leave-one-out term 10 of 14, spread term 10 of 14, validation-set or early-stopping term 3 of 14 (pattern match, upper bounds). Read: [[2]](#ref-2), [[8]](#ref-8), [[4]](#ref-4). Known-item recall 0.67.
- M12 imagined-speech-eeg-chance-reference. Inclusion rule: accuracy referenced against chance (stated level, above-chance test, kappa or permutation null); a term in related work counts. Ledger: slot-filled 6,960, pattern match 167 unique studies; published usual design 95 of 167 (no chance term, all years). Target time: chance term 13 of 14 (pattern match). Read: [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2). Known-item recall 0.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg.bib](hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg.bib).

1. <a id="ref-1"></a>Saha, P., Fels, S. “Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG.” *Proc. AAAI Conference on Artificial Intelligence*, 2019, 33, 10019-10020. doi:[10.1609/aaai.v33i01.330110019](https://doi.org/10.1609/aaai.v33i01.330110019). arXiv:[1904.04352](https://arxiv.org/abs/1904.04352). Target. [wiki: arxiv-1904.04352](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04352/article.md)
2. <a id="ref-2"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; the dataset and comparator of the target; covariance descriptors, 10-fold cross-validation, kappa against chance. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
3. <a id="ref-3"></a>Zhang, D., Yao, L., Zhang, X., Wang, S., Chen, W., Boots, R., et al. “Cascade and Parallel Convolutional Recurrent Neural Networks on EEG-based Intention Recognition for Brain Computer Interface.” *Proc. AAAI Conference on Artificial Intelligence*, 2018, 32. doi:[10.1609/aaai.v32i1.11496](https://doi.org/10.1609/aaai.v32i1.11496). arXiv:[1708.06578](https://arxiv.org/abs/1708.06578). Prior; parallel convolutional and recurrent branches on motor-intention EEG; named by citation.
4. <a id="ref-4"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9, 135371-135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Later; same dataset, per-subject 10-fold cross-validation; state of the art for M06 and M12. [later] [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
5. <a id="ref-5"></a>Saha, P., Fels, S., Abdul-Mageed, M. “Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts.” *Proc. IEEE ICASSP 2019*, 2019, 2762-2766. doi:[10.1109/ICASSP.2019.8682330](https://doi.org/10.1109/ICASSP.2019.8682330). arXiv:[1904.04358](https://arxiv.org/abs/1904.04358). Concurrent; same group; CNN, LSTM and autoencoder on KARA ONE with an ablation of the individual networks. [concurrent] [wiki: arxiv-1904.04358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04358/article.md)
6. <a id="ref-6"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; binomial chance bound. [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
7. <a id="ref-7"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; accuracies tested against chance. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
8. <a id="ref-8"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). Prior; cited by the target; 10-fold cross-validation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md) [wiki: pmc-5206788-kumar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-kumar/article.md)
9. <a id="ref-9"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Proc. Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Concurrent; same group; extends the ICASSP 2019 pipeline. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)

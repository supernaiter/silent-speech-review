# EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech

Young-Eun Lee, Seo-Hyun Lee. arXiv preprint, 2021; 10th International Winter Conference on Brain-Computer Interface, 2022. [doi:10.1109/BCI53720.2022.9735124](https://doi.org/10.1109/BCI53720.2022.9735124) · [arXiv:2112.09239](https://arxiv.org/abs/2112.09239)

## Verdict

EEG-Transformer [[1]](#ref-1) adds a self-attention module after an EEGNet-style network (M06) and decodes 13 classes from ten a-priori Broca/Wernicke channels (M05). M06 is standard: none of 33 prior imagined-speech EEG decoders used attention (Appendix), but without an attention-free baseline, parameter count or ablation the claimed gain is not shown. M05 is standard: the same authors used the identical ten channels seven months earlier [[2]](#ref-2). M12 is behind the best comparable work [[3]](#ref-3): the stated 11.11% chance level does not fit 13 classes and repeats the authors' nine-speaker paper word for word [[2]](#ref-2), and no per-subject spread is given. The abstract's single-channel and ear-EEG claim has no result in the paper.

## Against the field, component by component

### M06 Decoding: self-attention after an EEGNet-style network

**Usual approach:** Prior imagined-speech EEG decoders used a shallow classifier on hand-crafted features (22 of 33, pattern match, Appendix) or a convolutional or recurrent network (13 of 33); none of the 33 had a self-attention or transformer layer.

**State of the art:** On the same 13-class word set, the group's [later] Diff-E (2023) reaches 60.63% against 32.78% for EEGNet (22 participants, 64 channels, one fixed-seed 80/20 split) [[4]](#ref-4); the paper's 35.07% (nine subjects, ten channels, five folds) is on another protocol. Under one protocol with three seeds, attention-based EEGConformer scores 10.62% against 11.26% for EEGNet on 11-class imagined speech (2025) [[5]](#ref-5).

A transformer had already decoded EEG recorded during spoken and heard sentences [[6]](#ref-6). Up to 2021 the only other imagined-speech attention decoder is [concurrent] same-laboratory work (Appendix), with the ablation this paper lacks: EEGNet 0.5106, with multi-head attention 0.5648, four words [[7]](#ref-7). EEG-Transformer claims improved performance (§IV) and fewer parameters (Abstract) with no EEGNet row, parameter count or complexity measurement (§III.B); the authors themselves expect gains from tuning the module (§IV). A design with no prior in the population whose effect is not measured is standard. Verdict: standard.

### M05 Sensors: a-priori language-area channel subset

**Usual approach:** 16 of 33 prior decoders name a 62-, 64- or 128-channel montage (pattern match, Appendix); 4 used an a-priori anatomical subset, such as language-area sets [[8]](#ref-8) or frontal and temporal electrodes [[9]](#ref-9).

**State of the art:** On five-class Track 3 data, 19 backward-selected channels give 75.2% against 71.2% with all 64 (kNN, 10-fold, 2024) [[10]](#ref-10) [later]; the paper has no full-montage comparison.

The authors had used the same ten channels for nine-speaker identification in 2021-05 [[2]](#ref-2). The [concurrent] same-group paper on nine subjects and this word set used 64 channels and 100 trials per class, four times the trials (inference), for 46.54 ± 9.37% [[11]](#ref-11), so it does not isolate channel count. Verdict: standard.

### M12 Evaluation: chance level, spread and selection

**Usual approach:** 20 of 33 prior decoders state a chance level or an above-chance term (pattern match, Appendix). The paper states 11.11% chance for 13 classes and reports means over five folds (§II.C, §III.A).

**State of the art:** [later] MultiDiffNet (2025) separates train, validation, seen-subject and unseen-subject tests and reports three seeds: 15.55% seen and 11.62% unseen on 11-class imagined speech [[5]](#ref-5).

Uniform chance for 13 balanced classes is 7.69%, and 11.11% is 1/9 (inference). The authors' 2021-05 paper gives the same sentence for nine speakers, where it holds [[2]](#ref-2); the [concurrent] same-group paper states 7.7% for these 13 classes [[11]](#ref-11). Read priors tied chance to the class count: a binomial bound at p = 1/3 [[12]](#ref-12), 33.3% for three classes [[13]](#ref-13), and 16.67% for six words with nested cross-validation [[3]](#ref-3), the best comparable work. EEG-Transformer names no selection data and gives no per-subject accuracy or spread (§III.A). Verdict: behind (best comparable work).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagined and overt speech, nine subjects | Cued imagined speech | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Not stated: per subject or pooled | Per-subject training | – | not reported |
| M04 Use-time action | Imagined or overt word, offline | Imagined speech | – | standard |
| M05 Sensors | Ten a-priori Broca/Wernicke channels | 62-, 64- or 128-channel montage (pattern match 16) | 19 of 64 channels, 75.2% vs 71.2%, five classes [[10]](#ref-10) | standard |
| M06 Processing and decoding | EEGNet-style CNN plus self-attention | Shallow classifier (pattern match 22) | 60.63%, 13 classes, one split [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None, closed set | No language model | – | standard |
| M08 Output | One of 13 classes | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue labels; rest source not stated | Cue-defined classes | – | standard |
| M12 Evaluation | Five folds; 11.11% chance for 13 classes; means only | Chance level stated (pattern match 20) | Validation split, unseen subjects, three seeds [[5]](#ref-5) | behind |
| M13 Device and cost | Offline analysis | Offline analysis | – | standard |

## Where the claims outrun the evidence

- "The proposed method improved the BCI performance" (§IV) has no baseline, parameter count or test (§III).
- "Only single channel EEG or ear-EEG can be used to decode the imagined speech" (Abstract): §II.D announces a single-channel test and a connectivity test, and §III reports neither; the authors' single-channel results are for speaker identification [[2]](#ref-2).
- The 11.11% chance overstates chance: 35.07% is 4.6 times 7.69% (inference), not 3.2 times (§II.C).
- The Fig. 1 caption describes splitting "an image into fixed-size patches", not the C x T EEG input of §II.C.
- The overt-imagined gap, 14.43 points or 29% of 49.5% (inference), is called significant "but not so huge" (§III.A) without per-subject values.

## What the field needs next

- M06: EEGNet with and without the module on the same folds, matched parameter budget and tuning, paired per subject [[7]](#ref-7).
- M12: accuracy against 1/13 chance with a binomial or permutation bound, per-subject spread and nested selection [[3]](#ref-3).
- M05: the ten-channel subset against the 64-channel montage on the same trials, and the single-channel or ear-EEG test the abstract claims.

## Questions for the authors

- Is the model trained per subject or on pooled subjects, and are folds stratified by class?
- Where do the rest-class epochs come from, and how many are there beside the 300 word trials?
- Which epoch is reported, and what are the per-subject accuracies and parameter counts with and without attention?

## Appendix: literature search

Setting: scalp-EEG decoders of imagined, covert or inner speech into a closed set, one population for all three topics. Target first public 2021-12 (arXiv v1); prior before 2021-06, [concurrent] 2021-06 to 2022-06. Population: 33 prior decoders, the published target-time study list of the M12 chance-reference table (before 2021-04) with 2021-04 to 2021-05 checked; a dataset without a decoding result and a speaker-identification study [[2]](#ref-2) fall outside it; 0 unclassified.

**M06 imagined-speech-eeg-self-attention-decoder** (new topic). Inclusion rule: the population above; the design compared is the decoder family (shallow classifier, convolutional or recurrent network, self-attention or transformer layer); related-work mentions do not count. Ledger counts: slot-filled 7,345 unique studies; pattern match 167 unique studies (256 folders), plus 39 full-text-only folders. Designs at target time (pattern match, body text): shallow classifier 22, convolutional or recurrent network 13 (CNN 10, RNN 8; overlapping), self-attention or transformer 0 of 33. Full-text scan up to 2021: hits are the target and [concurrent] [[7]](#ref-7) only. Counterexample outside the population, read: [[6]](#ref-6) (spoken and heard speech EEG). Read: [[4]](#ref-4) (Sec. 4.1, Table 1), [[5]](#ref-5) (Sec. 4.1, imagined-speech table). Known-item recall 1.0 (2 of 2).

**M05 imagined-speech-eeg-a-priori-electrode-subset** (published topic table, reused and appended). Inclusion rule: the population above; the design compared is the electrode set: full montage, data-driven selection or an a-priori anatomical subset. Ledger counts: slot-filled 7,329 unique studies; pattern match 167 unique studies (256 folders). At target time: 62-, 64- or 128-channel montage named 16 of 33 (pattern match); a-priori anatomical subset 4; montage not named by the pattern 13. Same-group prior, read: [[2]](#ref-2). Read: [[8]](#ref-8) (Sec. 2), [[9]](#ref-9) (Methods), [[10]](#ref-10) (Table 2).

**M12 imagined-speech-eeg-chance-reference** (published topic table, reused and appended). Inclusion rule: the population above; the design compared is whether accuracy is referenced to a chance level, a test against chance or a permutation null. Ledger counts: slot-filled 6,960 unique studies; pattern match 167 unique studies (256 folders). At target time: chance term 20 of 33, none 13, permutation null 1, held-out-subject term 13, validation-set or early-stopping term 10 (pattern match, upper bounds, overlapping). Rule of three for behind: [[12]](#ref-12), [[13]](#ref-13), [[3]](#ref-3) read, chance tied to the class count. Read: [[2]](#ref-2) (Sec. 2.2.2), [[11]](#ref-11) (Secs. II-III, Table I), [[5]](#ref-5) (Sec. 4.1). Known-item recall of the published table 0.0 (0 of 1 seed in the ledger pattern population).

## References

Numbered by first citation. BibTeX in the same order and keys: [eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech.bib](eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech.bib).

1. <a id="ref-1"></a>Lee, Y., Lee, S. “EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech.” *2022 10th International Winter Conference on Brain-Computer Interface (BCI)*, 2022, 1–4. doi:[10.1109/BCI53720.2022.9735124](https://doi.org/10.1109/BCI53720.2022.9735124). arXiv:[2112.09239](https://arxiv.org/abs/2112.09239). Target. arXiv v1 (15 Dec 2021); conference version February 2022. [wiki: arxiv-2112.09239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.09239/article.md)
2. <a id="ref-2"></a>Lee, S., Lee, Y., Lee, S. “Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG.” *arXiv preprint*, 2021. arXiv:[2105.14787](https://arxiv.org/abs/2105.14787). Prior (same authors); nine-speaker identification with the same framework, channels and chance sentence; deciding prior for M05. [wiki: arxiv-2105.14787](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.14787/article.md)
3. <a id="ref-3"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). Prior; nested cross-validation and class-count chance; best comparable work for M12. [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md) [wiki: pmc-7472624-hyperopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hyperopt/article.md)
4. <a id="ref-4"></a>Kim, S., Lee, Y., Lee, S., Lee, S. “Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG.” *Proc. Interspeech 2023*, 2023, 1159–1163. doi:[10.21437/Interspeech.2023-1381](https://doi.org/10.21437/Interspeech.2023-1381). arXiv:[2307.14389](https://arxiv.org/abs/2307.14389). Same group; 13-class word set with 22 participants; state of the art for M06. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg) [wiki: arxiv-2307.14389](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.14389/article.md) [wiki: arxiv-2307-14389-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307-14389-diffe/article.md) [wiki: isca-kim23g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g_interspeech/article.md) [wiki: isca-kim23g-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g-diffe/article.md)
5. <a id="ref-5"></a>Zhang, M., Shapovalenko, K., Shao, Y., Guo, E., Pradhan, P. “MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding.” *arXiv preprint; preliminary version at the NeurIPS 2025 Workshop: Foundation Models*, 2025. arXiv:[2511.18294](https://arxiv.org/abs/2511.18294). Common-protocol benchmark with three seeds, incl. EEGConformer and EEGNet on 11-class imagined speech; state of the art for M12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multidiffnet-a-multi-objective-diffusion-framework-for-generalizable-brain-decoding) [wiki: arxiv-2511.18294](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294/article.md) [wiki: arxiv-2511-18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-18294-multidiff/article.md) [wiki: arxiv-2511.18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294-multidiff/article.md)
6. <a id="ref-6"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “EEG based Continuous Speech Recognition using Transformers.” *arXiv preprint*, 2020. arXiv:[2001.00501](https://arxiv.org/abs/2001.00501). Prior; transformer on EEG recorded during spoken and heard sentences; counterexample for M06. [wiki: arxiv-2001.00501-eegtransformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00501-eegtransformer/article.md)
7. <a id="ref-7"></a>Lee, D., Kim, S., Lee, K. “Decoding High-level Imagined Speech using Attention-based Deep Neural Networks.” *2022 10th International Winter Conference on Brain-Computer Interface (BCI)*, 2022, 1–4. doi:[10.1109/BCI53720.2022.9734310](https://doi.org/10.1109/BCI53720.2022.9734310). arXiv:[2112.06922](https://arxiv.org/abs/2112.06922). Same laboratory; multi-head attention after EEGNet with an ablation on four words. [concurrent] [wiki: arxiv-2112.06922](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.06922/article.md) [wiki: arxiv-2112-06922-adnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112-06922-adnn/article.md)
8. <a id="ref-8"></a>Pawar, D., Dhage, S. “Multiclass covert speech classification using extreme learning machine.” *Biomedical Engineering Letters*, 2020, 10(2), 217–226. doi:[10.1007/s13534-020-00152-x](https://doi.org/10.1007/s13534-020-00152-x). Prior; language-area channel sets (M05). [wiki: doi-10.1007-s13534-020-00152-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s13534-020-00152-x/article.md) [wiki: pmc-7235109-elm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7235109-elm/article.md)
9. <a id="ref-9"></a>Chengaiyan, S., Retnapandian, A. S., Anandan, K. “Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals.” *Cognitive Neurodynamics*, 2020, 14, 1-19. doi:[10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5). Prior; frontal and temporal electrodes only (M05). [wiki: doi-10.1007-s11571-019-09558-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s11571-019-09558-5/article.md)
10. <a id="ref-10"></a>Shah, U., Alzubaidi, M., Mohsen, F., Alam, T., Househ, M. “Ensemble-based feature engineering mechanism to decode imagined speech from brain signals.” *Informatics in Medicine Unlocked*, 2024, 47, 101491. doi:[10.1016/j.imu.2024.101491](https://doi.org/10.1016/j.imu.2024.101491). Channel selection on Track 3 data; state of the art for M05. [later] [wiki: doi-10.1016-j.imu.2024.101491](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.imu.2024.101491/article.md)
11. <a id="ref-11"></a>Lee, S., Lee, Y., Lee, S. “Toward Imagined Speech based Smart Communication System: Potential Applications on Metaverse Conditions.” *arXiv preprint*, 2021. arXiv:[2112.08569](https://arxiv.org/abs/2112.08569). Same group; CSP and SVM on the 13-class word set with 7.7% chance. [concurrent] [wiki: arxiv-2112.08569](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.08569/article.md)
12. <a id="ref-12"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; binomial chance bound (M12). [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
13. <a id="ref-13"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; chance tied to three classes (M12). [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md)

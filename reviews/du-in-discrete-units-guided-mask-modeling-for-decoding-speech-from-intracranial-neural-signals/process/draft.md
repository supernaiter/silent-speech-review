# Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals

Hui Zheng, Hai-Teng Wang, Wei-Bang Jiang, Zhong-Tao Chen, Li He, Pei-Yang Lin, Peng-Hu Wei, Guo-Guang Zhao, Yun-Zhe Liu. Advances in Neural Information Processing Systems 37 (NeurIPS 2024), 2024. [doi:10.52202/079017-2542](https://doi.org/10.52202/079017-2542) · [arXiv:2405.11459](https://arxiv.org/abs/2405.11459)

## Verdict

At first public (arXiv v1, 2024-05) Du-IN's 62.70% top-1 accuracy on its own 61-word sEEG reading task [[1]](#ref-1) was the best result on that task, 16.9 points above the strongest earlier design re-run on the same splits, EEG-Conformer at 45.82% [[2]](#ref-2), with no earlier published result on the dataset<!--calc-->; today the same group's [later] BrainStratify reaches 66.35% with the same input [[3]](#ref-3). The lead comes from per-subject self-supervised pretraining, which lifts the identical encoder from 56.29% to 62.70% on all 12 subjects while the earlier self-supervised sEEG models BrainBERT and Brant fall to 7.50% and 12.42%: ahead by result, though label-free sEEG pretraining for speech already existed in the uncited brain2vec [[4]](#ref-4). Channel selection is standard, and the claim of the first speech decoding from a single sEEG electrode is wrong [[5]](#ref-5). The strongest confound is that the headline pretraining set includes the test trials' recordings; without the task recordings the pretraining gain shrinks from 6.4 to 3.7 points<!--calc-->.

## Against the field, component by component

### M03 Training: self-supervised pretraining of the neural encoder

**Usual approach:** Of 188 earlier intracranial speech and language decoders (Appendix), 185 train their neural encoder only on labelled trials, as in Moses et al. [[6]](#ref-6); three learn representations without labels first: brain2vec on sEEG [[4]](#ref-4), BrainBERT on sEEG [[7]](#ref-7) and the Neural Latent Aligner on ECoG of natural speaking [[8]](#ref-8). Du-IN pretrains each subject's encoder on 15 hours of unlabelled sEEG, as a vector-quantized autoencoder and then by masked prediction of its codes (Sec. 3.4).

**State of the art:** [later] BrainStratify (2025), 66.35% on the same task and input with the same two-stage pretraining plus a multi-codex quantizer [[3]](#ref-3); in 2024 Du-IN's 62.70% had no matched competitor.

The authors credit BrainBERT, evaluated on listening tasks (App. C), and take symmetric masking from LaBraM (Sec. 3.4), but their remark that self-supervision in BCI "is far from being explored" (Sec. 2.3) skips brain2vec, which reached 53% on a 10-class few-shot word task across held-out participants [[4]](#ref-4). Du-IN shows the approach pays on 61 produced words: pretraining adds 6.4 points over the same encoder from scratch, on 12 of 12 subjects, paired standard error 1.1 points<!--calc-->, while BrainBERT and Brant sit far below even the unpretrained Du-IN (Table 2). The [concurrent] ECoG pretraining of Yuan et al. [[9]](#ref-9) does not take this away. Verdict: ahead by result; the design was not new, and all baselines are the authors' re-runs (App. C).

### M05 Sensors: channel subset and the single-electrode claim

**Usual approach:** Among 32 earlier speech decoders that use a channel subset (Appendix), the most common design is a data-driven filter before decoding (14 of 32), then anatomical subsets chosen a priori (8). Du-IN keeps the top 10 channels ranked by a trained decoder's contribution scores (Sec. 4.3), an embedded ranking with one earlier instance.

**State of the art:** [later] BrainStratify's label-free channel groups, 66.44% against 66.35% with Du-IN's top-10 channels (2025) [[3]](#ref-3); with one sEEG shaft, Petrosyan et al. reached 58% on 26 words plus silence from 6 channels in 2022 [[5]](#ref-5).

Selection lifts accuracy from 30.12% with all 109.75 channels to 55.92% with 12.25 (Table 1), which says more about overfitting about 3,000 trials per subject to about 110 inputs than about how few contacts speech needs<!--calc-->. The claim of the first speech decoding from a single sEEG electrode (Sec. 7) ignores Petrosyan et al., who used only the contacts of one shaft [[5]](#ref-5); Du-IN's released lists also span several shafts (run_cls.py:421-425). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt reading of 61 Chinese words; about 12 h of non-task sEEG for pretraining | Cued overt word reading trials | – | standard |
| M02 Training-only supervision | Word labels for fine-tuning; pretraining without labels | Class labels | – | standard |
| M03 Training and adaptation | Per-subject VQ autoencoder, then masked code prediction (15 h), then fine-tuning | Labelled-trial training only (185) | 66.35%, BrainStratify (2025) [[3]](#ref-3) | ahead |
| M04 Use-time action | Overt reading at a visual cue; offline | Cued overt word reading | – | standard |
| M05 Sensors | Top 10 channels by a trained decoder's contribution scores | Data-driven filter before decoding (14) | 66.44%, label-free groups, BrainStratify (2025) [[3]](#ref-3) | standard |
| M06 Processing and decoding | Channels fused per 100 ms patch, Transformer, 61-way head | Multi-channel convolutional or Transformer encoders | – | standard |
| M07 Lexicon and LM | None (closed set of 61 words) | No lexicon or language model | – | standard |
| M08 Output | One word label per trial | Word label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted word identity | Prompt identity | – | standard |
| M12 Evaluation | Per-subject 80/10/10 trial split, six seeds; baselines re-run | Per-subject trial split | – | standard |
| M13 Device and cost | Clinical sEEG; offline | Offline analysis of clinical recordings | – | standard |

## Where the claims outrun the evidence

- **Pretraining on test-trial signals.** The 62.70% model is pretrained on 15 hours per subject that include the 3 hours of task recordings (Sec. 4.2, Table 3). Excluding them gives 60.02%; the authors attribute the drop to less data (Sec. 4.5), but the variants differ in both amount and test overlap.
- **Selection in the released code.** Validation ties are broken by test accuracy (run_cls.py:741-746), channels are z-scored over all trials before the split (run_cls.py:167), and the "selected according to train-set" channels (Sec. 4.2) are fixed lists (run_cls.py:421-425). The gains far exceed what these choices could add, but absolute values are optimistic.
- **Scope.** The authors limit the result to closed-set decoding of 61 words (Sec. 5); no subject- or block-held-out test is reported (Sec. 4.1-4.2).

## What the field needs next

- **M03:** pretraining without any recording of the test blocks, against pretraining of equal duration that includes them.
- **M05:** channel ranking inside each training fold, against one-shaft and anatomical subsets of equal size.
- **M12:** a block-held-out split, so that test trials share no session with training trials.

## Questions for the authors

- Which six seeds were used? The released code defaults to one (run_cls.py:879).
- Were z-score statistics and channel ranking computed on training trials only, and do test trials share blocks with training trials?
- Why is Petrosyan et al. 2022 not discussed next to the single-electrode claim?

## Appendix: literature search

- **M03 intracranial-speech-decoder-self-supervised-pretraining.** Inclusion rule: human decoders of speech or language (words, phonemes, syllables, sentences, speech acoustics or speech activity; produced, attempted, imagined or perceived) from intracranial recordings (ECoG, sEEG, depth or intracortical electrodes), first public before 2023-11; journal papers dated 2023 without a month are counted as prior; design compared: whether the neural encoder is first trained with a self-supervised or other label-free objective on unlabelled neural recordings, or only on labelled trials; pretrained speech, audio or language models on the stimulus or output side and pseudo-labels from a supervised decoder do not count; reviews, non-decoding analyses and non-speech tasks are excluded; versions merged by title. Counts: slot filled 1,526 unique studies; keyword matches for intracranial recording terms 794 unique studies, of which 185 meet the rule (18 of them dated 2023 without a month), plus 3 prior studies cited by the target or by later papers: 188 studies; 2 further studies first public 2023-11 are [concurrent]. Design labels: 185 of 188 train only on labelled trials (confirmed; studies whose main text has a self-supervised, masked-modelling, contrastive, unlabelled-data, vector-quantization or wav2vec term, 8 unique, were read at the matching passage); 3 of 188 learn representations without labels first: brain2vec (2022-12) [[4]](#ref-4), BrainBERT (2023-02) [[7]](#ref-7), Neural Latent Aligner (2023-07) [[8]](#ref-8), the first and third read at the abstract. Works the target cites outside this population: Brant, LaBraM, DeWave, Neuro-BERT, EEG-Conformer and other scalp-EEG or generic models are excluded (not intracranial speech decoders); Population Transformer (2024-06) is [concurrent]. Six further keyword matches in the main text were read at the matching passage: all first public 2025-2026, four of them citing brain2vec. Read in full or at the deciding passage: [[6]](#ref-6), [[3]](#ref-3). Known-item recall: 1.0 (3 of 3, later self-supervised intracranial speech decoders).
- **M05 neural-speech-channel-subset-selection.** Inclusion rule: decoders of produced, attempted, imagined or covert speech from EEG, MEG, ECoG, sEEG or intracortical recordings that decode from a channel subset smaller than the recorded array, or decode or rank single channels, first public before 2023-11; perception-only decoding, reviews, analyses with no decoder run on the subset, artifact-only channel removal and non-neural sensors are excluded; a hardware-fixed montage is not a subset; versions count once. Counts: slot filled 7,329 unique studies; keyword matches 37 unique studies in study summaries and 410 further records in the main text; prior population at the target's time 32 unique studies (24 from the topic table's 2021-12 population plus 8 first public 2021-12 to 2023-10), 3 of them on sEEG; 9 [concurrent]. Design labels (confirmed, per study): data-driven filter 14, anatomical subset a priori 8, single-channel ranking or decoding 6, wrapper search with the decoder 3, embedded selection from a trained model 1. Read at the deciding passage: [[5]](#ref-5), [[3]](#ref-3). Known-item recall: 1.0 in this population (3 of 3: Angrick et al. 2021, Petrosyan et al. 2022, bioRxiv 2022.08.04.502829); 0.71 in the topic table's earlier run.

## References

Numbered by first citation. BibTeX in the same order and keys: [du-in-discrete-units-guided-mask-modeling-for-decoding-speech-from-intracranial-neural-signals.bib](du-in-discrete-units-guided-mask-modeling-for-decoding-speech-from-intracranial-neural-signals.bib).

1. <a id="ref-1"></a>Zheng, H., Wang, H., Jiang, W., Chen, Z., He, L., Lin, P., et al. “Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals.” *Advances in Neural Information Processing Systems*, 2024, 37, 79996–80033. doi:[10.52202/079017-2542](https://doi.org/10.52202/079017-2542). arXiv:[2405.11459](https://arxiv.org/abs/2405.11459). Target. [wiki: arxiv-2405.11459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.11459/article.md)
2. <a id="ref-2"></a>Song, Y., Zheng, Q., Liu, B., Gao, X. “EEG Conformer: Convolutional Transformer for EEG Decoding and Visualization.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2023, 31, 710–719. doi:[10.1109/TNSRE.2022.3230250](https://doi.org/10.1109/TNSRE.2022.3230250). Prior; strongest baseline in the target's first version, re-run by the target.
3. <a id="ref-3"></a>Zheng, H., Wang, H., Jing, Y., Lin, P., Zhao, H., Chen, W., et al. “BrainStratify: Coarse-to-Fine Disentanglement of Intracranial Neural Dynamics.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2505.20480](https://doi.org/10.48550/arXiv.2505.20480). arXiv:[2505.20480](https://arxiv.org/abs/2505.20480). Later; same group; best result on the 61-word task. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brainstratify-coarse-to-fine-disentanglement-of-intracranial-neural-dynamics) [wiki: arxiv-2505.20480](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.20480/article.md)
4. <a id="ref-4"></a>Lesaja, S., Stuart, M., Shih, J. J., Soroush, P. Z., Schultz, T., Manic, M., et al. “Self-Supervised Learning of Neural Speech Representations From Unlabeled Intracranial Signals.” *IEEE Access*, 2022, 10, 133526–133538. doi:[10.1109/ACCESS.2022.3230688](https://doi.org/10.1109/ACCESS.2022.3230688). Prior; self-supervised pretraining on unlabelled sEEG for speech tasks; not cited by the target.
5. <a id="ref-5"></a>Petrosyan, A., Voskoboinikov, A., Sukhinin, D., Makarova, A., Skalnaya, A., Arkhipova, N., et al. “Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes with a compact and interpretable neural network.” *bioRxiv preprint*, 2022. doi:[10.1101/2022.06.07.495084](https://doi.org/10.1101/2022.06.07.495084). Prior; word decoding from one sEEG shaft; not cited by the target. [wiki: doi-10.1101-2022.06.07.495084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.06.07.495084/article.md)
6. <a id="ref-6"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385(3), 217–227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). Prior; supervised word classifier; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md)
7. <a id="ref-7"></a>Wang, C., Subramaniam, V., Yaari, A. U., Kreiman, G., Katz, B., Cases, I., et al. “BrainBERT: Self-supervised representation learning for intracranial recordings.” *International Conference on Learning Representations (ICLR 2023)*, 2023. doi:[10.48550/arXiv.2302.14367](https://doi.org/10.48550/arXiv.2302.14367). arXiv:[2302.14367](https://arxiv.org/abs/2302.14367). Prior; self-supervised sEEG model on listening tasks; cited and re-run by the target.
8. <a id="ref-8"></a>Cho, C. J., Chang, E., Anumanchipalli, G. “Neural Latent Aligner: Cross-trial Alignment for Learning Representations of Complex, Naturalistic Neural Data.” *Proceedings of the 40th International Conference on Machine Learning, PMLR 202*, 2023, 5661–5676. <https://proceedings.mlr.press/v202/cho23a.html> Prior; label-free ECoG representations of natural speaking; cited by the target.
9. <a id="ref-9"></a>Yuan, B. A., Makin, J. G. “Improving Speech Decoding from ECoG with Self-Supervised Pretraining.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2405.18639](https://doi.org/10.48550/arXiv.2405.18639). arXiv:[2405.18639](https://arxiv.org/abs/2405.18639). Concurrent; self-supervised ECoG pretraining. [concurrent] [wiki: arxiv-2405.18639](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.18639/article.md)

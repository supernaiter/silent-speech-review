# EEG-Based Speech Decoding: A Novel Approach Using Multi-Kernel Ensemble Diffusion Models

Soowon Kim, Ha-Na Jo, Eunyeong Ko. 13th International Conference on Brain-Computer Interface (BCI), 2025. [doi:10.1109/BCI65088.2025.10931652](https://doi.org/10.1109/BCI65088.2025.10931652) · [arXiv:2411.09302](https://arxiv.org/abs/2411.09302)

## Verdict

The ensemble's 85.47% on 13-class overt-speech EEG from 22 participants (Table I) [[1]](#ref-1) has no published comparator, then or now: beside it stand only the authors' runs of earlier methods, best 57.06% (Lee et al.), and the nearest published number, Diff-E's 60.63%, is imagined speech of the same participants [[2]](#ref-2) (Appendix). The decoder (M06) is standard: its diffusion-plus-autoencoder core is Diff-E's, and the new element, averaging three branches with kernel sizes 51, 101 and 201, is never compared with one branch (Table II). The 28.41-point lead over Lee et al. is therefore unassigned between Diff-E's design and the ensemble<!--calc-->. The strongest confound is the signal: the classifier learns from high-gamma EEG recorded while participants speak aloud (§II-E-2), a band suspected of muscle contamination even in imagined speech [[3]](#ref-3), with no control for articulation. Evaluation (M12) is behind the same laboratory's earlier practice, one fixed-seed 20% split against five-fold cross-validation [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), so "robustness and generalization" (§III) is asserted, not measured.

## Against the field, component by component

### M06 Decoding: ensemble of multi-kernel diffusion branches

**Usual approach:** Before this paper the one dated diffusion decoder for EEG was Diff-E (2023) [[2]](#ref-2), a single DDPM with a conditional autoencoder and a linear classifier on its latent; 0 of 1 earlier diffusion EEG decoders ensembled branches (Appendix). This paper averages three such branches (§II-C); its loss weight of 0.1, RMSProp cyclic schedule, 500 epochs and fixed-seed 20% test split repeat Diff-E's [[2]](#ref-2).

**State of the art:** On this overt word set the paper's 85.47% (2024) is still the only result (Appendix). The [later] MultiDiffNet (2025) tests a Diff-E-type decoder on held-out subjects, and its own ablation scores 13.76% without the DDPM against 11.62% with it on 11-class imagined speech [[7]](#ref-7).

Table II removes the DDPMs (68.12%) or the DDPMs and the decoder (55.89%) from all three branches at once; no row reports one branch or several seeds of one kernel size. So the abstract's "significantly outperforms individual models" has no row behind it, and crediting the gain to "the ensemble of DDPMs with varying kernel sizes" (§III) is untested. What Table II does show is Diff-E's ablation again: removing the diffusion stage costs 17.35 points here (20% relative), against 14.04 points on imagined speech of the same participants [[2]](#ref-2)<!--calc-->. This confirms the direction of Diff-E's result on a second speech condition. The authors themselves cite earlier multi-scale EEG decoders (§I), so what is new is putting multi-scale kernels on Diff-E. Verdict: standard, because that departure is never measured (Table II).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued overt speech, 12 words or phrases plus rest, 22 participants | Cued speech of a closed word set | – | standard |
| M02 Training-only supervision | L1 reconstruction through a conditional autoencoder per branch, weight 0.1 | Class labels; reconstruction terms in the Diff-E line | – | standard |
| M03 Training and adaptation | Not stated whether per participant or pooled | Per-participant training | – | not reported |
| M04 Use-time action | Overt speech | Instructed speech condition | – | standard |
| M05 Sensors | 64-channel EEG, high-gamma band during speaking | Multichannel scalp EEG | – | standard |
| M06 Processing and decoding | Three DDPM-autoencoder-classifier branches, kernels 51, 101, 201; averaged outputs | Single DDPM-autoencoder-classifier (Diff-E); earlier diffusion EEG decoders (1) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of 13 classes | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue labels | Cue-defined classes | – | standard |
| M12 Evaluation | One fixed-seed 20% split; no test, no chance level | Cross-validation in the same laboratory's earlier decoders | – | behind |
| M13 Device and cost | Offline analysis | Offline analysis | – | not applicable |

## Where the claims outrun the evidence

- Muscle activity (M05). The decoder sees high-gamma EEG recorded while the words are spoken; the sole safeguard is unnamed "automatic methods" for EMG removal (§II-E-2). A review of EEG speech decoding cites studies showing that high-gamma EEG activity can be muscular even in imagined speech [[3]](#ref-3). With no lower-band result, no EMG reference and no comparison with the imagined condition of the same participants [[2]](#ref-2), the 85.47% is not shown to be cortical, and the aim of helping people with speech impairments (Abstract) does not follow.
- "Significantly" (Abstract; §III) rests on means and standard deviations with no test, and no chance level is stated (7.7% for 13 balanced classes)<!--calc-->.
- The last row of Table II beats EEGNet on accuracy (55.89% against 42.73%) but trails it on AUC (72.34% against 81.00%) (Tables I-II); Diff-E's matching row printed an AUC below 50% beside 47.01% accuracy [[2]](#ref-2); neither paper says how AUC is computed.
- "Robustness and generalization" (§III) rest on one random 20% split with a fixed seed and no new session or participant (§II-D). Three earlier decoders from the same laboratory cross-validate, the best comparable being EEG-Transformer on this 13-class word set, five folds, 35.07% on imagined speech [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6).
- No validation set is described (§II-D); Diff-E's released script, with the same split rule, a fixed seed and 500 epochs, keeps the best test-set epoch [[2]](#ref-2).
- Whether the Table I baselines were retrained on this split is not stated (§III).

## What the field needs next

- M06: report each kernel size alone and a three-seed ensemble of one kernel size on the same split.
- M05: rerun the decoder below the gamma band, with EMG reference channels regressed out, and on the imagined condition of the same participants.
- M12: five-fold cross-validation with validation-selected epochs, per-participant accuracy against chance, and a held-out-participant test.

## Questions for the authors

- What does a single branch with kernel 51, 101 or 201 score on the same split, and what does an ensemble of three seeds of one kernel size score?
- Is each model trained per participant or pooled, and do the ± values span participants?
- Which epoch is reported, how was it chosen, and do accuracy and AUC come from the same epoch?
- Which automatic EMG removal was used, and what accuracy remains when the gamma band is excluded?
- Were the Table I baselines retrained on this split, and will the code be released?

## Appendix: literature search

Setting: diffusion models inside EEG decoders of any task (M06), as in the topic table. Target first public 2024-11 (arXiv v1); prior before 2024-05, [concurrent] 2024-05 to 2025-05, [later] after 2025-05.

**M06 diffusion-model-eeg-decoding** (topic table, appended). Inclusion rule: EEG decoding studies (classification, text or speech decoding) that train a denoising diffusion model as part of the decoder, jointly with a classifier, as a feature learner or to generate training samples; diffusion used only to synthesize EEG, reviews and non-generative uses of "diffusion" are excluded; versions count once. Counts: slot-filled 7,345 unique studies; pattern match 13 unique studies. Merged by title, with the target's reference list screened by the same rule: 10 included studies, of which 1 prior (Diff-E [[2]](#ref-2)), 1 of unresolved date (generated-sample augmentation, no source text), 2 [concurrent] and 5 [later] besides the target; the target's references 22 to 24 are diffusion models without EEG and are excluded. Usual design at the target's time: one DDPM with a conditional autoencoder and a latent classifier, 1 of 1 dated prior (confirmed); ensembles of diffusion branches, 0 of 1. Known-item recall 1.0 (Diff-E and the target are both among the keyword matches). Read at the passages with the cited values: [[2]](#ref-2) (Secs. 3-4, Tables 1-2), [[7]](#ref-7) (Tables 1, 17).

**Overt-speech results on this word set.** Six other studies use the same Korea University word set (12 words or phrases plus rest), found by its ethics approval number or word list across all source texts: imagined-speech decoders with 22, 16, 9 and 9 participants, a spoken-to-imagined transfer study with 7 and a voice-reconstruction study. None reports overt-speech word accuracy for the 22 participants.

**M12 split and repetition** (no topic table). Yardstick: best comparable work, the same laboratory's EEG word decoders, read at the passages giving their protocols: EEG-Transformer, five-fold cross-validation, 13 classes, 35.07% [[4]](#ref-4); DAL, five-fold cross-validation repeated four times [[5]](#ref-5); deep metric learning, five-fold cross-validation per subject [[6]](#ref-6). Three of three cross-validate; the target uses one split.

## References

Numbered by first citation. BibTeX in the same order and keys: [eeg-based-speech-decoding-a-novel-approach-using-multi-kernel-ensemble-diffusion-models.bib](eeg-based-speech-decoding-a-novel-approach-using-multi-kernel-ensemble-diffusion-models.bib).

1. <a id="ref-1"></a>Kim, S., Jo, H., Ko, E. “EEG-Based Speech Decoding: A Novel Approach Using Multi-Kernel Ensemble Diffusion Models.” *2025 13th International Conference on Brain-Computer Interface (BCI)*, 2025. doi:[10.1109/BCI65088.2025.10931652](https://doi.org/10.1109/BCI65088.2025.10931652). arXiv:[2411.09302](https://arxiv.org/abs/2411.09302). Target. Fixed version arXiv:2411.09302v1 (14 Nov 2024). [wiki: arxiv-2411.09302](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.09302/article.md)
2. <a id="ref-2"></a>Kim, S., Lee, Y., Lee, S., Lee, S. “Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG.” *Proc. Interspeech 2023*, 2023, 1159–1163. doi:[10.21437/Interspeech.2023-1381](https://doi.org/10.21437/Interspeech.2023-1381). arXiv:[2307.14389](https://arxiv.org/abs/2307.14389). Prior (same group); deciding prior for M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg) [wiki: arxiv-2307.14389](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.14389/article.md) [wiki: arxiv-2307-14389-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307-14389-diffe/article.md) [wiki: isca-kim23g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g_interspeech/article.md) [wiki: isca-kim23g-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g-diffe/article.md)
3. <a id="ref-3"></a>Panachakel, J. T., Ramakrishnan, A. G. “Decoding Covert Speech From EEG-A Comprehensive Review.” *Frontiers in Neuroscience*, 2021, 15, 642251. doi:[10.3389/fnins.2021.642251](https://doi.org/10.3389/fnins.2021.642251). Review; high-gamma EEG and muscle artifacts. [wiki: doi-10.3389-fnins.2021.642251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2021.642251/article.md) [wiki: pmc-8116487-coverteeg-review](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8116487-coverteeg-review/article.md)
4. <a id="ref-4"></a>Lee, Y., Lee, S. “EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech.” *arXiv preprint; 10th International Winter Conference on Brain-Computer Interface (2022)*, 2021. arXiv:[2112.09239](https://arxiv.org/abs/2112.09239). Prior (same group, same word set); M12 yardstick. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech) [wiki: arxiv-2112.09239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.09239/article.md)
5. <a id="ref-5"></a>Lee, D., Kim, S., Lee, S. “DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder.” *arXiv preprint*, 2021. arXiv:[2107.07064](https://arxiv.org/abs/2107.07064). Prior (same laboratory); M12 yardstick. [wiki: arxiv-2107.07064](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.07064/article.md) [wiki: arxiv-2107-07064-dal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107-07064-dal/article.md)
6. <a id="ref-6"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363–1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Prior (same laboratory); M12 yardstick. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
7. <a id="ref-7"></a>Zhang, M., Shapovalenko, K., Shao, Y., Guo, E., Pradhan, P. “MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding.” *arXiv preprint*, 2025. arXiv:[2511.18294](https://arxiv.org/abs/2511.18294). Later diffusion EEG decoder tested on held-out subjects. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multidiffnet-a-multi-objective-diffusion-framework-for-generalizable-brain-decoding) [wiki: arxiv-2511.18294](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294/article.md) [wiki: arxiv-2511-18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-18294-multidiff/article.md) [wiki: arxiv-2511.18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294-multidiff/article.md)

# Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG

Soowon Kim, Young-Eun Lee, Seo-Hyun Lee, Seong-Whan Lee. Interspeech, 2023. [doi:10.21437/Interspeech.2023-1381](https://doi.org/10.21437/Interspeech.2023-1381) · [arXiv:2307.14389](https://arxiv.org/abs/2307.14389)

## Verdict

Diff-E [[1]](#ref-1) puts a denoising diffusion model inside an EEG decoder (M06) and adds a training-only reconstruction loss (M02). It is the earliest diffusion EEG decoder, as claimed (§1; 0 prior of 13, Appendix), but M06 is standard: the gain rests on one split, one seed and test-set scores, and a [later] multi-seed study found the DDPM lowered imagined-speech accuracy [[2]](#ref-2). M02 is standard: the same laboratory had trained a reconstruction decoder jointly with a classifier [[3]](#ref-3), and reconstruction without the DDPM gains nothing here (46.59% against 47.01%, Table 2). M12 is behind: 23 of 30 prior imagined-speech EEG decoders used cross-validation or repeated runs (Appendix), while Diff-E reports one 80/20 split with seed 42 and its released script keeps the best test-epoch score (main.py). The 14.04-point DDPM gain is an upper bound, and "significantly higher" (§4.1) has no test behind it (inference).

## Against the field, component by component

### M06 Decoding: diffusion model inside the decoder

**Usual approach:** In 2023 an imagined-speech EEG decoder was a classifier trained on class labels (26 of 30 prior decoders, pattern match, Appendix), and no prior EEG decoder trained a diffusion model: Diff-E is the earliest of 13 diffusion-EEG studies (full-text scan, Appendix).

**State of the art:** The [later] same-group DDPM ensemble (2024) reaches 85.47% on 13-class spoken-speech EEG, 68.12% without the DDPMs [[4]](#ref-4); on 11-class imagined speech, [later] MultiDiffNet (2025) scores 19.22% (seen subjects) without the DDPM against 15.55% with it [[2]](#ref-2).

Removing the DDPM drops accuracy from 60.63% to 46.59% (Table 2), 30% relative (inference). The released script scores the 260-trial test set in each of 500 epochs and keeps the best accuracy and, separately, the best AUC, with no validation set (main.py); a maximum over 500 test evaluations favours the model whose test score fluctuates most (inference). [later] evidence splits: the ensemble repeats the drop on spoken speech [[4]](#ref-4); MultiDiffNet, with validation data and repeated seeds, finds the reverse [[2]](#ref-2). Verdict: standard; new design (Appendix), unproven benefit.

### M02 Training-only supervision: reconstruction of the diffusion residual

**Usual approach:** 26 of 30 prior imagined-speech EEG decoders train on class labels alone; 4 carry an autoencoder, VAE or reconstruction term (pattern match, Appendix). Diff-E adds an L1 loss in which the autoencoder reconstructs the DDPM's error (Eq. 5), class loss weighted by α = 0.1 (§3.3).

**State of the art:** [later] MultiDiffNet (2025) finds its reconstruction decoder better without the DDPM: 19.22% against 15.55% for seen and 13.76% against 11.62% for unseen subjects, 11 classes [[2]](#ref-2).

DAL (2021, same laboratory) already shared one encoder between a classifier and a decoder trained with cross-entropy plus MSE at weight 0.9, on eight subjects and four words, and gained 7.42 points from its overt-speech reconstruction target [[3]](#ref-3); a VAE trained jointly with an EEG speech-recognition loss dates from 2020 [[5]](#ref-5). Diff-E cites neither (§7). What is new is the target, the DDPM residual, which belongs to M06. Verdict: standard.

### M12 Evaluation: split, repetition and selection

**Usual approach:** 23 of 30 prior imagined-speech EEG decoders use k-fold or leave-one-out cross-validation or repeated runs; 7 use neither (pattern match, Appendix). Diff-E holds out one stratified 20% of each subject's session-1 trials with seed 42 (§3.4; utils.py, main.py).

**State of the art:** [later] MultiDiffNet (2025) separates train, validation, seen-subject and unseen-subject tests and reports three seeds: 15.55% seen, 11.62% unseen on 11-class imagined speech [[2]](#ref-2).

On this word set the same group had used five-fold cross-validation (EEG-Transformer, nine subjects, 35.07%) [[6]](#ref-6) and stated the 7.7% chance level beside 46.54 ± 9.37% for CSP-SVM [[7]](#ref-7); Diff-E states neither a chance level nor a test (§4.1). It does not say whether the Table 1 baselines were retrained on its split (§4.1), and omits EEG-Transformer, which it cites. Verdict: behind, against the typical prior design (23 of 30) and the best comparable work [[6]](#ref-6).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagined speech, 22 participants | Cued imagined speech | – | standard |
| M02 Training-only supervision | L1 reconstruction of the DDPM residual | Class labels alone (pattern match 26) | 19.22% without vs 15.55% with DDPM [[2]](#ref-2) | standard |
| M03 Training and adaptation | Per-subject, session 1 | Per-subject training | – | standard |
| M04 Use-time action | Imagined word or phrase | Imagined speech | – | standard |
| M05 Sensors | 64-channel EEG, high-gamma | Multichannel scalp EEG | – | standard |
| M06 Processing and decoding | DDPM-conditioned autoencoder; encoder and classifier at test | No diffusion in prior EEG decoders (pattern match 0) | 85.47%, 13-class spoken speech [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None, closed set | No language model | – | standard |
| M08 Output | One of 13 classes | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue labels | Cue-defined classes | – | standard |
| M12 Evaluation | One 80/20 split, seed 42, best test epoch | Cross-validation or repeated runs (pattern match 23) | Validation split, unseen subjects, three seeds [[2]](#ref-2) | behind |
| M13 Device and cost | Offline analysis | Offline analysis | – | standard |

## Where the claims outrun the evidence

- "Significantly improves" (Abstract) rests on means and standard deviations with no test (Table 1).
- The headline 60.63% and 90.39% AUC (Table 1) are test-set maxima in the released code, accuracy and AUC kept separately (main.py); the paper gives no selection rule (§3.4).
- Table 2's encoder-classifier AUC, 46.27 ± 6.79, repeats the Table 1 accuracy of Lee et al. and lies below 50% beside 47.01% accuracy.
- "CAE alone does not offer any advantage over traditional machine learning" (§4.2) sets a CNN ablation against a CSP-SVM row of unstated protocol (Table 1).
- The authors concede non-public data, possibly too small for large models (§4.3).

## What the field needs next

- M12: rerun Diff-E, its ablations and the Table 1 baselines with validation-selected epochs, five folds and several seeds, against 7.7% chance [[7]](#ref-7).
- M06: test the DDPM on held-out subjects and a public imagined-speech set [[2]](#ref-2).
- M02: compare the DDPM-residual target with a denoising-autoencoder target at matched noise.

## Questions for the authors

- Which epoch is reported, and do accuracy and AUC come from the same epoch?
- Were the Table 1 baselines retrained on the same split, or taken from earlier runs?
- Do the ± values span subjects or runs, and why does the script run 21 of the 22 subjects?

## Appendix: literature search

Setting: field practice (M02, M12) is counted over scalp-EEG decoders of imagined, covert or inner speech; the diffusion absence (M06) over every EEG decoder, because the component came from generative modelling outside speech. Target first public 2023-07 (arXiv v1); prior before 2023-01, [concurrent] 2023-01 to 2024-01.

**M06 diffusion-model-eeg-decoding** (published topic table, reused and appended). Inclusion rule: EEG decoding studies (classification, text or speech decoding) that train a denoising diffusion model as part of the decoder, jointly with a classifier, as a feature learner, or to generate training samples; diffusion used only to synthesize EEG with no decoding result, reviews and non-generative "diffusion" are excluded; versions count once. Ledger counts: slot-filled 7,345 unique studies; pattern match 13 unique studies (17 folders), 0 prior, the target the earliest. Full-text scan for denoising-diffusion terms over 1,026 unique EEG studies (1,118 folders) first public up to 2023: generative hits are the four versions of the target; 4 non-generative uses excluded. Read in full: [[4]](#ref-4), [[2]](#ref-2). Known-item recall 1.0 (2 of 2).

**M02 imagined-speech-eeg-reconstruction-auxiliary-loss** (new topic). Inclusion rule: scalp-EEG decoders of imagined, covert or inner speech, first public before 2023-01; the design compared is a training-only reconstruction objective (autoencoder, VAE or reconstruction loss) beside the class-label loss, against a class-label loss alone; full-text counts are upper bounds; reviews, datasets without a decoder, intracranial recordings and analyses without a decoder are excluded; versions count once. Ledger counts: slot-filled 31 unique studies; pattern match 167 unique studies (256 folders). Target-time population: 30 prior decoders, 13 entries excluded (5 reviews, 3 intracranial, 3 analyses, 1 identity decoding, 1 dataset), 0 unclassified. Designs (pattern match): class labels alone 26; autoencoder or VAE term 3; reconstruction-loss term 1; diffusion 0. Read in full: [[3]](#ref-3), [[5]](#ref-5) (EEG during overt speech, outside the population), [[2]](#ref-2). Named by citation: Lee et al. 2020, the dataset's source and a Table 1 row. Known-item recall 0.5 (1 of 2).

**M12 imagined-speech-eeg-split-repetition-and-selection** (new topic). Inclusion rule: the same population; the design compared is k-fold or leave-one-out cross-validation or repeated runs against one fixed split, and whether selection data are named apart from the test data; full-text counts are upper bounds; versions count once. Ledger counts: slot-filled 6,960 unique studies; pattern match 167 unique studies (256 folders); target-time population 30. Designs (pattern match, overlapping): cross-validation or leave-one-out 23 (repeated runs or seeds 4, all within these); neither 7; validation-set or early-stopping term 8; held-out-subject term 10; chance term 16. Added by hand: [[7]](#ref-7) (same group and word set). Read in full: [[6]](#ref-6), [[3]](#ref-3), [[7]](#ref-7), [[2]](#ref-2). Known-item recall 0.67 (2 of 3).

## References

Numbered by first citation. BibTeX in the same order and keys: [diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg.bib](diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg.bib).

1. <a id="ref-1"></a>Kim, S., Lee, Y., Lee, S., Lee, S. “Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG.” *Proc. Interspeech 2023*, 2023, 1159–1163. doi:[10.21437/Interspeech.2023-1381](https://doi.org/10.21437/Interspeech.2023-1381). arXiv:[2307.14389](https://arxiv.org/abs/2307.14389). Target. arXiv v1 (26 Jul 2023) carries the same text as the Interspeech paper; code at https://github.com/yorgoon/DiffE. [wiki: arxiv-2307.14389](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.14389/article.md) [wiki: arxiv-2307-14389-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307-14389-diffe/article.md) [wiki: isca-kim23g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g_interspeech/article.md) [wiki: isca-kim23g-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g-diffe/article.md)
2. <a id="ref-2"></a>Zhang, M., Shapovalenko, K., Shao, Y., Guo, E., Pradhan, P. “MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding.” *arXiv preprint; preliminary version at the NeurIPS 2025 Workshop: Foundation Models*, 2025. arXiv:[2511.18294](https://arxiv.org/abs/2511.18294). State of the art for M02 and M12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multidiffnet-a-multi-objective-diffusion-framework-for-generalizable-brain-decoding) [wiki: arxiv-2511.18294](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294/article.md) [wiki: arxiv-2511-18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-18294-multidiff/article.md) [wiki: arxiv-2511.18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294-multidiff/article.md)
3. <a id="ref-3"></a>Lee, D., Kim, S., Lee, S. “DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder.” *arXiv preprint*, 2021. arXiv:[2107.07064](https://arxiv.org/abs/2107.07064). Prior (same laboratory); deciding prior for M02. [wiki: arxiv-2107.07064](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.07064/article.md) [wiki: arxiv-2107-07064-dal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107-07064-dal/article.md)
4. <a id="ref-4"></a>Kim, S., Jo, H., Ko, E. “EEG-Based Speech Decoding: A Novel Approach Using Multi-Kernel Ensemble Diffusion Models.” *arXiv preprint*, 2024. arXiv:[2411.09302](https://arxiv.org/abs/2411.09302). State of the art for M06 (same group). [later] [wiki: arxiv-2411.09302](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.09302/article.md)
5. <a id="ref-5"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Constrained Variational Autoencoder for improving EEG based Speech Recognition Systems.” *arXiv preprint*, 2020. arXiv:[2006.02902](https://arxiv.org/abs/2006.02902). Prior; deciding prior for M02. [wiki: arxiv-2006.02902-eegvae](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.02902-eegvae/article.md)
6. <a id="ref-6"></a>Lee, Y., Lee, S. “EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech.” *arXiv preprint; 10th International Winter Conference on Brain-Computer Interface (2022)*, 2021. arXiv:[2112.09239](https://arxiv.org/abs/2112.09239). Prior (same group, same word set); deciding prior for M12. [wiki: arxiv-2112.09239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.09239/article.md)
7. <a id="ref-7"></a>Lee, S., Lee, Y., Lee, S. “Toward Imagined Speech based Smart Communication System: Potential Applications on Metaverse Conditions.” *arXiv preprint*, 2021. arXiv:[2112.08569](https://arxiv.org/abs/2112.08569). Prior (same group, same word set); deciding prior for M12. [wiki: arxiv-2112.08569](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.08569/article.md)

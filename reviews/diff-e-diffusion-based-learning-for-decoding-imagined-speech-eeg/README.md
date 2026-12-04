# Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG

Soowon Kim, Young-Eun Lee, Seo-Hyun Lee, Seong-Whan Lee. Interspeech, 2023. [doi:10.21437/Interspeech.2023-1381](https://doi.org/10.21437/Interspeech.2023-1381) · [arXiv:2307.14389](https://arxiv.org/abs/2307.14389)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagined speech, 22 participants | Cued imagined speech |  | ● Standard (Recording protocol of the source dataset (Lee et al. 2020).) |
| M02 Teacher signal | L1 reconstruction of the DDPM residual | No reconstruction term | 27 of 32 | ● Standard (Joint reconstruction and classifier predates it [@lee2021dal]; the w/o-DDPM ablation trains separately (Sec. 4.2).) |
| M03 Train / calibrate | Per-subject, session 1 | Per-subject training |  | ● Standard (No cross-subject transfer.) |
| M04 Use-time act | Imagined word or phrase | Imagined speech |  | ● Standard (Unchanged from the source dataset.) |
| M05 Sensing | 64-channel EEG, high-gamma | Multichannel scalp EEG |  | ● Standard (Per-trial z-scoring only in the code.) |
| M06 Decoding | DDPM-conditioned autoencoder; encoder and classifier at test | No diffusion model | 1,026 of 1,026 | ● Standard (0 of 1,026 EEG studies up to 2023 used diffusion (Appendix); repetition not shown: ± unit unstated, no paired per-subject result, test-set epoch selection in the script.) |
| M07 Runtime aids | None, closed set | No language model |  | ● Standard (Closed set of 13 classes.) |
| M08 Output | One of 13 classes | Class label |  | ● Standard (Unchanged from the source dataset.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue labels | Cue-defined classes |  | ● Standard (Unchanged from the source dataset.) |
| M12 Evaluation | One 80/20 split, seed 42; script keeps best test epoch | Cross-validation or repeated runs | 24 of 32 | ▼ Behind (Three read same-laboratory priors cross-validate [@lee2021dal; @lee2021dml; @lee2021eegtransformer]; Table 2 AUC row duplicates a Table 1 accuracy.) |
| M13 Hardware & limits | Offline analysis | Offline analysis |  | ● Standard (No device, latency or online use.) |

</details>

## Verdict

Diff-E [[1]](#ref-1) puts a denoising diffusion model inside an EEG decoder (M06) and adds a training-only reconstruction loss (M02). No prior EEG study used a diffusion model (0 of 1,026 up to 2023, Appendix), but M06 is standard: the ± unit is unstated, no per-subject paired result is given, and the released script selects epochs on the test set, so the repetition an ahead call needs is not shown. M02 is standard: the same laboratory had trained a reconstruction decoder jointly with a classifier [[2]](#ref-2). M12 is behind: three read prior decoders cross-validate, including the group's own on this word set [[3]](#ref-3), while Diff-E reports one 80/20 split with seed 42. The 14.04-point DDPM gain (Table 2) is measured on test-selected epochs in the released script, so its size is not established, and "significantly higher" (§4.1) has no test behind it (inference).

## Against the field, component by component

### M06 Decoding: diffusion model inside the decoder

**Usual approach:** No EEG study first public up to 2023 used a diffusion model (0 of 1,026, full-text scan, Appendix); the authors claim the first for imagined-speech EEG (§1). An EEG-to-image diffusion decoder is [concurrent] [[4]](#ref-4).

**State of the art:** The [later] same-group DDPM ensemble (2024) reaches 85.47% on 13-class spoken-speech EEG, 68.12% without the DDPMs, with Diff-E's fixed-seed 20% test [[5]](#ref-5); [later] MultiDiffNet (2025) scores 19.22% (seen subjects) without the DDPM against 15.55% with it on 11-class imagined speech, chance 9.1% (inference) [[6]](#ref-6).

Removing the DDPM drops accuracy from 60.63% to 46.59% (Table 2), 30% relative (inference). The released script scores the 260-trial test set in each of 500 epochs and keeps the best accuracy and, separately, the best AUC, with no validation set (main.py). The ensemble's drop rests on the same single-split protocol and task change (spoken speech) [[5]](#ref-5), so it is not independent repetition. Verdict: standard.

### M02 Training-only supervision: reconstruction of the diffusion residual

**Usual approach:** 27 of 32 prior imagined-speech EEG decoders have no autoencoder, VAE or reconstruction term (pattern match, Appendix). Diff-E adds an L1 loss in which the autoencoder reconstructs the DDPM's error (Eq. 5), class loss weighted by α = 0.1 (§3.3).

**State of the art:** In [later] MultiDiffNet (2025), with the DDPM off, adding its reconstruction decoder leaves seen-subject accuracy at 19.22% and raises unseen-subject accuracy from 11.36% to 13.76% (11 classes) [[6]](#ref-6).

DAL (2021, same laboratory) shared one encoder between a classifier and a decoder, cross-entropy weighted 0.9 and MSE 0.1, on eight subjects and four words, and gained 7.42 points from its overt-speech reconstruction target [[2]](#ref-2); a VAE trained jointly with an EEG speech-recognition loss dates from 2020 [[7]](#ref-7). Diff-E cites neither (§7). Its w/o-DDPM row trains the autoencoder and classifier separately (§4.2), so it does not test a joint loss. What is new is the target, the DDPM residual, which belongs to M06. Verdict: standard.

### M12 Evaluation: split, repetition and selection

**Usual approach:** 24 of 32 prior imagined-speech EEG decoders mention k-fold or leave-one-out cross-validation or repeated runs; 8 use neither (pattern match, upper bound, Appendix). Diff-E holds out one stratified 20% of each subject's session-1 trials with seed 42 (§3.4; utils.py, main.py).

**State of the art:** [later] MultiDiffNet (2025) separates train, validation, seen-subject and unseen-subject tests and reports three seeds: 15.55% seen, 11.62% unseen on 11-class imagined speech [[6]](#ref-6).

Three read priors from the same laboratory cross-validate: DAL, five folds repeated four times [[2]](#ref-2); deep metric learning, five folds [[8]](#ref-8); and the best comparable, EEG-Transformer on this 13-class word set, five folds, nine subjects, 35.07% [[3]](#ref-3). The group also stated the 7.7% chance level beside 46.54 ± 9.37% for CSP-SVM [[9]](#ref-9); Diff-E states neither a chance level nor a test (§4.1), nor whether the Table 1 baselines were retrained on its split (§4.1). Verdict: behind (best comparable work).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagined speech, 22 participants | Cued imagined speech | – | standard |
| M02 Training-only supervision | L1 reconstruction of the DDPM residual | No reconstruction term (pattern match 27) | Decoder adds 11.36 to 13.76% unseen, DDPM off [[6]](#ref-6) | standard |
| M03 Training and adaptation | Per-subject, session 1 | Per-subject training | – | standard |
| M04 Use-time action | Imagined word or phrase | Imagined speech | – | standard |
| M05 Sensors | 64-channel EEG, high-gamma | Multichannel scalp EEG | – | standard |
| M06 Processing and decoding | DDPM-conditioned autoencoder; encoder and classifier at test | No diffusion model (pattern match 1,026) | 85.47%, 13-class spoken speech [[5]](#ref-5) | standard |
| M07 Lexicon and LM | None, closed set | No language model | – | standard |
| M08 Output | One of 13 classes | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue labels | Cue-defined classes | – | standard |
| M12 Evaluation | One 80/20 split, seed 42; script keeps best test epoch | Cross-validation or repeated runs (pattern match 24) | Validation split, unseen subjects, three seeds [[6]](#ref-6) | behind |
| M13 Device and cost | Offline analysis | Offline analysis | – | standard |

## Where the claims outrun the evidence

- "Significantly improves" (Abstract) rests on means and standard deviations with no test (Table 1).
- The paper gives no selection rule (§3.4); the released script keeps the best test accuracy and the best test AUC separately over 500 epochs (main.py), so the 60.63% and 90.39% of Table 1 may be such maxima.
- Table 2's encoder-classifier AUC, 46.27 ± 6.79, repeats the Table 1 accuracy of Lee et al. and lies below 50% beside 47.01% accuracy.
- "CAE alone does not offer any advantage over traditional machine learning" (§4.2) sets the w/o-DDPM row (46.59%) against a CSP-SVM row (46.27%) of unstated protocol (Tables 1-2).
- The authors concede non-public data, possibly too small for large models (§4.3).

## What the field needs next

- M12: rerun Diff-E, its ablations and the Table 1 baselines with validation-selected epochs, five folds and several seeds, against 7.7% chance [[9]](#ref-9).
- M06: test the DDPM on held-out subjects and a public imagined-speech set [[6]](#ref-6).
- M02: compare the DDPM-residual target with a denoising-autoencoder target at matched noise.

## Questions for the authors

- Which epoch is reported, and do accuracy and AUC come from the same epoch?
- Were the Table 1 baselines retrained on the same split, or taken from earlier runs?
- Do the ± values span subjects or runs, and why does the script run 21 of the 22 subjects?

## Appendix: literature search

Setting: field practice (M02, M12) is counted over scalp-EEG decoders of imagined, covert or inner speech; the diffusion absence (M06) over every EEG study, because the authors' claim and the component concern EEG decoding; diffusion decoders of other signals first public in 2023 are [concurrent] and do not change the count. Target first public 2023-07 (arXiv v1); prior before 2023-01, [concurrent] 2023-01 to 2024-01.

**M06 diffusion-model-eeg-decoding** (published topic table, reused and appended). Inclusion rule: EEG decoding studies (classification, text or speech decoding) that train a denoising diffusion model as part of the decoder, jointly with a classifier, as a feature learner, or to generate training samples; diffusion used only to synthesize EEG with no decoding result, reviews and non-generative "diffusion" are excluded; versions count once. Ledger counts: slot-filled 7,345 unique studies; pattern match 13 unique studies (17 folders, all years), 0 prior. Full-text scan for denoising-diffusion terms over 1,026 unique EEG studies (1,118 folders) first public up to 2023 or of unknown year: generative hits are the four versions of the target; 4 non-generative uses excluded. [concurrent]: [[4]](#ref-4) (2023-06), not in the ledger. Read (passages with the cited values): [[5]](#ref-5) (Secs. II-III, Table II), [[6]](#ref-6) (Sec. 4.1, Tables 1, 13, 17, App. D.1). Known-item recall 1.0 (2 of 2).

**M02 imagined-speech-eeg-reconstruction-auxiliary-loss** (new topic). Inclusion rule: scalp-EEG decoders of imagined, covert or inner speech, first public before 2023-01; the design compared is a training-only reconstruction objective (autoencoder, VAE or reconstruction loss) beside the class-label loss, against no such term; full-text counts are upper bounds; reviews, datasets without a decoder, intracranial recordings and analyses without a decoder are excluded; versions count once. Ledger counts: slot-filled 31 unique studies; pattern match 167 unique studies (256 folders). Target-time population: 32 prior decoders (30 by ledger pattern; 2 same-group studies outside it, [[8]](#ref-8) and [[9]](#ref-9)), 13 entries excluded (5 reviews, 3 intracranial, 3 analyses, 1 identity decoding, 1 dataset), 0 unclassified. Designs (pattern match): no reconstruction term 27; autoencoder or VAE term 4; reconstruction-loss term 1; diffusion 0. Read: [[2]](#ref-2) (Secs. 2.4, 3), [[7]](#ref-7) (Sec. 2; EEG during overt speech, outside the population). Named by citation: Lee et al. 2020, the dataset's source and a Table 1 row. [concurrent]: [[10]](#ref-10) (same group, EEG-to-voice generator). Known-item recall 0.5 (1 of 2).

**M12 imagined-speech-eeg-split-repetition-and-selection** (new topic). Inclusion rule: the same population; the design compared is k-fold or leave-one-out cross-validation or repeated runs against one fixed split, and whether selection data are named apart from the test data; full-text counts are upper bounds; versions count once. Ledger counts: slot-filled 6,960 unique studies; pattern match 167 unique studies (256 folders); target-time population 32. Designs (pattern match, overlapping): cross-validation or leave-one-out 24 (repeated runs or seeds 4, all within these); neither 8; validation-set or early-stopping term 8; held-out-subject term 10; chance term 18. Rule of three for behind: [[2]](#ref-2), [[8]](#ref-8), [[3]](#ref-3) read and cross-validated. Read: [[3]](#ref-3) (Secs. II-III), [[8]](#ref-8) (Secs. II-D, III-B), [[9]](#ref-9) (Secs. II-III, Table I). Known-item recall 0.67 (2 of 3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, S., Lee, Y., Lee, S., Lee, S. “Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG.” *Proc. Interspeech 2023*, 2023, 1159–1163. doi:[10.21437/Interspeech.2023-1381](https://doi.org/10.21437/Interspeech.2023-1381). arXiv:[2307.14389](https://arxiv.org/abs/2307.14389). Target. arXiv v1 (26 Jul 2023) carries the same text as the Interspeech paper; code at https://github.com/yorgoon/DiffE. [wiki: arxiv-2307.14389](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.14389/article.md) [wiki: arxiv-2307-14389-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307-14389-diffe/article.md) [wiki: isca-kim23g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g_interspeech/article.md) [wiki: isca-kim23g-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g-diffe/article.md)
2. <a id="ref-2"></a>Lee, D., Kim, S., Lee, S. “DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder.” *arXiv preprint*, 2021. arXiv:[2107.07064](https://arxiv.org/abs/2107.07064). Prior (same laboratory); deciding prior for M02. [wiki: arxiv-2107.07064](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.07064/article.md) [wiki: arxiv-2107-07064-dal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107-07064-dal/article.md)
3. <a id="ref-3"></a>Lee, Y., Lee, S. “EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech.” *arXiv preprint; 10th International Winter Conference on Brain-Computer Interface (2022)*, 2021. arXiv:[2112.09239](https://arxiv.org/abs/2112.09239). Prior (same group, same word set); deciding prior for M12. [wiki: arxiv-2112.09239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.09239/article.md)
4. <a id="ref-4"></a>Bai, Y., Wang, X., Cao, Y., Ge, Y., Yuan, C., Shan, Y. “DreamDiffusion: Generating High-Quality Images from Brain EEG Signals.” *arXiv preprint*, 2023. arXiv:[2306.16934](https://arxiv.org/abs/2306.16934). EEG-to-image diffusion decoder. [concurrent]
5. <a id="ref-5"></a>Kim, S., Jo, H., Ko, E. “EEG-Based Speech Decoding: A Novel Approach Using Multi-Kernel Ensemble Diffusion Models.” *arXiv preprint*, 2024. arXiv:[2411.09302](https://arxiv.org/abs/2411.09302). State of the art for M06 (same group). [later] [wiki: arxiv-2411.09302](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.09302/article.md)
6. <a id="ref-6"></a>Zhang, M., Shapovalenko, K., Shao, Y., Guo, E., Pradhan, P. “MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding.” *arXiv preprint; preliminary version at the NeurIPS 2025 Workshop: Foundation Models*, 2025. arXiv:[2511.18294](https://arxiv.org/abs/2511.18294). State of the art for M02 and M12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multidiffnet-a-multi-objective-diffusion-framework-for-generalizable-brain-decoding) [wiki: arxiv-2511.18294](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294/article.md) [wiki: arxiv-2511-18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-18294-multidiff/article.md) [wiki: arxiv-2511.18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294-multidiff/article.md)
7. <a id="ref-7"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Constrained Variational Autoencoder for improving EEG based Speech Recognition Systems.” *arXiv preprint*, 2020. arXiv:[2006.02902](https://arxiv.org/abs/2006.02902). Prior; deciding prior for M02. [wiki: arxiv-2006.02902-eegvae](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.02902-eegvae/article.md)
8. <a id="ref-8"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363–1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Prior (same laboratory; reference [31] of the target); deciding prior for M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
9. <a id="ref-9"></a>Lee, S., Lee, Y., Lee, S. “Toward Imagined Speech based Smart Communication System: Potential Applications on Metaverse Conditions.” *arXiv preprint*, 2021. arXiv:[2112.08569](https://arxiv.org/abs/2112.08569). Prior (same group, same word set); deciding prior for M12. [wiki: arxiv-2112.08569](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.08569/article.md)
10. <a id="ref-10"></a>Lee, Y., Lee, S., Kim, S., Lee, S. “Towards Voice Reconstruction from EEG during Imagined Speech.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2023, 37(5), 6030–6038. doi:[10.1609/aaai.v37i5.25745](https://doi.org/10.1609/aaai.v37i5.25745). arXiv:[2301.07173](https://arxiv.org/abs/2301.07173). Same group; reference [11] of the target. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech) [wiki: arxiv-2301.07173](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.07173/article.md) [wiki: arxiv-2301-07173-neurotalk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301-07173-neurotalk/article.md) [wiki: doi-10.1609-aaai.v37i5.25745](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v37i5.25745/article.md)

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
- [`components/M02/imagined-speech-eeg-reconstruction-auxiliary-loss.csv`](../../components/M02/imagined-speech-eeg-reconstruction-auxiliary-loss.csv): M02 topic "imagined-speech-eeg-reconstruction-auxiliary-loss", every candidate paper with its decision (31 slot-filled, 167 pattern match, usual design in 27, 4 read in full)
- [`components/M06/diffusion-model-eeg-decoding.csv`](../../components/M06/diffusion-model-eeg-decoding.csv): M06 topic "diffusion-model-eeg-decoding", every candidate paper with its decision (7345 slot-filled, 13 pattern match, usual design in 3, 3 read in full)
- [`components/M12/imagined-speech-eeg-split-repetition-and-selection.csv`](../../components/M12/imagined-speech-eeg-split-repetition-and-selection.csv): M12 topic "imagined-speech-eeg-split-repetition-and-selection", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 24, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A high-performance neuroprosthesis for speech decoding and avatar control](../a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/) (2023). Text, voice and avatar from ECoG in one participant hold as a demonstration; sensor and decoder are standard, and an LM trained on the test pool inflates the text result.
- [A high-performance speech neuroprosthesis](../a-high-performance-speech-neuroprosthesis/) (2023). Large-vocabulary attempted-speech decoding in one participant holds; sensor, decoder and LM were already in the field, and the resolution attribution and cross-study ratios outrun the evidence.
- [Decoding and synthesizing tonal language speech from brain activity](../decoding-and-synthesizing-tonal-language-speech-from-brain-activity/) (2023). Separate tone and syllable streams (M06) are standard: tone sub-networks and recognize-then-synthesize exist in earlier interfaces. Synthesis evaluation (M12) is behind: no decoder-level null.
- [Decoding of the speech envelope from EEG using the VLAAI deep neural network](../decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network/) (2023). Deep decoder, pooled training with fine-tuning, and unseen-subject and second-corpus tests are all standard; nonlinearity helps at equal span, but the block gain mixes depth with a longer EEG span.
- [Decoding speech perception from non-invasive brain recordings](../decoding-speech-perception-from-non-invasive-brain-recordings/) (2023). Contrastive M/EEG decoding (M06) and subject-layer pooling (M03) were ahead in 2022 and are now standard; tests reuse training participants, and EEG headline and EEG zero-shot claims outrun the data.
- [Direct speech reconstruction from sensorimotor brain activity with optimized deep learning models](../direct-speech-reconstruction-from-sensorimotor-brain-activity-with-optimized-deep-learning/) (2023). Per-subject pipeline/architecture search (M06) is standard: prior in video-to-speech, gain only vs a random draw. M12 nulls are standard; released code scores 92-100% word ID on target spectrograms.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

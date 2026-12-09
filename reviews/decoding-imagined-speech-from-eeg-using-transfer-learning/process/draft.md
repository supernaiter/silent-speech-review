# Decoding Imagined Speech From EEG Using Transfer Learning

Jerrin Thomas Panachakel, Ramakrishnan Angarai Ganesan. IEEE Access 9:135371-135383, 2021 (published 29 September 2021). [doi:10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196)

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06), band-wise mean phase coherence (MPC) and magnitude-squared coherence (MSC) packed as an image for a frozen ImageNet ResNet50, and training (M03), with 17 overlapping windows per trial. Both are standard: cross-channel input precedes it in 5 of 43 prior decoders, coherence among them [[2]](#ref-2), ImageNet weights precede it on MEG [[3]](#ref-3) (Appendix), and no run isolates either. "Superior ... on every subject" (Sec. VII) rests on comparator rows from other partitions, some mistranscribed (Tables 3-5). The strongest confound is the dataset: the word cue stays on screen during imagery [[4]](#ref-4), and a [later] trial-grouped re-analysis finds only short versus long, separable by duration-linked muscle and visual signals, clearly above chance [[5]](#ref-5). The augmentation ablation (Fig. 5) also changes the number of updates, so it does not show that windows add information; evaluation (M12) is standard.

## Against the field, component by component

### M06 Processing: connectivity image into a frozen ResNet50

**Usual approach:** Per-channel features: 38 of 43 prior decoders feed no cross-channel estimator; the other 5 use channel covariance [[4]](#ref-4), [[6]](#ref-6) or band-wise coherence [[2]](#ref-2) (Appendix).

**State of the art:** Tates et al. (2026) [later], same dataset, trial-grouped folds, pairwise tasks: long words and vowels near chance, short versus long at a median of about 0.75 [[5]](#ref-5), against the paper's means of 88.8% and 92.8% on those two-class tasks with another decoder (inference).

The authors note that earlier work used channel cross-covariance (Sec. I), so their first-use claim narrows to MPC and MSC. Chengaiyan et al. fed band-wise coherence, |S_AB|²/(S_AA S_BB), to RNN and DBN decoders in 2019 [[2]](#ref-2), uncited. MPC input appears in none of the 43 priors (Appendix) but is shown on one dataset. No run sets the image against MPC alone, MSC alone or covariance; ablation covers bands only, for one task (Fig. 11). Gamma (30-70 Hz) scores highest (Sec. V), where Tates et al. read high-weight edge features above 40 Hz as muscle [[5]](#ref-5). Verdict: standard.

### M03 Training: frozen ImageNet weights and window augmentation

**Usual approach:** Training from scratch: 1 of 43 priors uses an image-pretrained backbone, on MEG [[3]](#ref-3); 14 of 43 name overlapping windows or augmentation (keyword matches, Appendix), and Nguyen et al. cut three overlapping 2-s epochs per trial of this dataset [[4]](#ref-4).

**State of the art:** Jhilal et al. (2026) [later], MEG, imagined speech versus silence: pretrained ResNet-18 90.4% against 81.6% from random initialisation (balanced accuracy, 10-fold) [[7]](#ref-7); the paper has no such arm.

The "first" claim (Sec. I) holds for scalp EEG, 0 of 32 priors, not for imagined speech (Appendix) [[3]](#ref-3). With all layers frozen and no random-initialisation arm, the value of ImageNet features is unmeasured. Without augmentation, accuracy sits at about 49-57% against 50% chance (Fig. 5), which the authors attribute to fewer training data (Sec. V); under a 100-epoch cap with patience 30 (Sec. IV-D), the augmented arm also gets 17 times more updates per epoch (inference). Verdict: standard.

### M12 Evaluation: comparator rows and chance

**Usual approach:** Within-subject k-fold or random trial split, 28 of 43 priors (keyword matches, Appendix), as Nguyen et al. ran on this dataset [[4]](#ref-4); the paper does the same over whole test trials (Sec. IV-D).

**State of the art:** Tates et al. (2026) [later], same dataset: pooled medians 0.74 with trial-grouped folds against 0.89 stratified, 0.55 after imagery ends [[5]](#ref-5).

Table 3 lists S2 as 70.8 ± 7.8 where Nguyen et al. give 70.0 ± 7.8 [[4]](#ref-4). The Saha and Fels short-word row (Table 4) repeats the first six of their vowel values (Table 5); Saha and Fels show those tasks only as bars, from one 80/20 split [[6]](#ref-6). Table 6 gives S10 and S14 for the authors' wavelet DNN, whose cited version reports S1, S5, S8 and S9 only [[8]](#ref-8). The uncited Singh and Gumaste report 58.6% on vowels [[9]](#ref-9), so the ranking stands. Chance enters only through kappa (Eq. 3), untested. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued, paced imagery of the prompt; no user training | Prompted imagery | – | standard |
| M02 Training-only supervision | Class labels, cross-entropy | Class labels | – | standard |
| M03 Training and adaptation | Frozen ImageNet ResNet50, two trained dense layers; 17 overlapping 1-s windows per training trial | Training from scratch; of 43 prior (pattern match 42) | MEG, pretrained vs random initialisation 90.4% vs 81.6% [[7]](#ref-7) [later] | standard |
| M04 Use-time action | Cued imagined speech, offline; word cue on screen during imagery | Cued imagined speech | – | standard |
| M05 Sensors | 64-channel scalp EEG, 256 Hz, 8-70 Hz | Scalp EEG | – | standard |
| M06 Processing and decoding | Band-wise MPC and MSC packed into 64×64×3 → frozen ResNet50 → dense layers | Per-channel features; of 43 prior (pattern match 38) | Same data, trial-grouped folds: long words near chance, short vs long about 0.75 [[5]](#ref-5) [later] | standard |
| M07 Lexicon and LM | None (closed set of 2 or 3 prompts) | No lexicon | – | standard |
| M08 Output | Class label | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cued prompt identity | Cue as reference | – | standard |
| M12 Evaluation | Per-subject 10-fold CV over whole trials, 15% validation, kappa; no test against chance | Within-subject k-fold or random split; of 43 prior (pattern match 28) | Same data, trial-grouped vs stratified folds 0.74 vs 0.89 [[5]](#ref-5) [later] | standard |
| M13 Device and cost | Offline; about 4 min training on one GPU | Offline | – | standard |

## Where the claims outrun the evidence

- "Superior" (Sec. VII) against "comparable" (Sec. I), on comparators from other partitions (Table 3; Table 6).
- Fig. 6 counts 1,600 trials per short-word prompt; at 100 per prompt per session [[4]](#ref-4) and 6 participants (Table 2), 600 (inference).
- Short versus long is explained by word complexity (Sec. V); duration and the on-screen cue explain it too [[5]](#ref-5).

## What the field needs next

- M06: the MPC and MSC image against MPC only, MSC only and covariance on identical trial-level folds.
- M03: frozen, fine-tuned and random backbones; augmentation at a matched number of updates.
- M12: trial-grouped folds, a post-imagery window and a test against chance [[5]](#ref-5).

## Questions for the authors

- Were validation windows drawn from trials with other windows in training?
- What does "Normalization" in Fig. 2 compute?
- Where do the Saha and Fels short-word and wavelet-DNN S10 and S14 values come from?
- Which seeds were used, and how many epochs ran without augmentation?

## Appendix: literature search

Shared setting for all topics: decoders of imagined, covert, inner or silent speech from human electrophysiological recordings (scalp EEG, MEG, ECoG, depth or intracortical). Target first public 2021-09; prior before 2021-03, [concurrent] 2021-03 to 2022-03. Body-text search of all papers up to 2022 or undated (stage term and electrophysiology term each at least 3 times, reference lists removed): 428 decisions, each include or exclude; 43 unique prior studies (32 scalp EEG), 0 unclassified. Excluded: 173 [later], 15 [concurrent], 46 reviews or commentaries (the same group's 2021-04 review among them), 36 without a speech-imagery decoder, 32 overt-only, 19 perception-only, 20 non-electrophysiological, 4 attempted speech of impaired participants, 3 datasets without a decoder, others off task; versions merged. Same-group priors: [[8]](#ref-8) and a 2020 wavelet decoder on KARA ONE; the group's EMBC 2021 paper on phase synchronization, which the target cites, is [concurrent]. ASU priors: [[4]](#ref-4), [[6]](#ref-6), [[9]](#ref-9), [[8]](#ref-8) and a 2020 report by Singh and Gumaste; [later] ASU work: [[5]](#ref-5) and a 2026 study reporting ASU only as training fit.

- M03 imagenet-pretrained-vision-backbone-neural-speech (published table, reused). Inclusion rule: decoders that initialize a backbone pretrained on natural images, frozen or fine-tuned, on any neural signal. Slot-filled 1,526; keyword matches 8 unique studies (all years). Target time: ImageNet term 3 of 43, confirmed 1 (Dash et al. [[3]](#ref-3), MEG; the other 2 in related work or references); scalp EEG 0 of 32. Read: [[3]](#ref-3), [[7]](#ref-7). Known-item recall 1.0.
- M03 neural-signal-training-augmentation (published table, reused). Inclusion rule: perturbing or cropping real training recordings; overlapping windows from training trials count. Slot-filled 1,526; keyword matches 45 unique studies (all years). Target time: window or augmentation term 14 of 43 (11 of 32 scalp EEG). Read: [[4]](#ref-4), [[5]](#ref-5). Known-item recall 1.0.
- M06 imagined-speech-eeg-connectivity-feature-decoder (published table, reused). Inclusion rule: connectivity estimators fed to the decoder; channel covariance counts here, as the target counts it (Sec. I). Slot-filled 7,345; keyword matches 21 unique studies (all years). Target time: connectivity term 19 of 43; cross-channel input confirmed in 5 (covariance 4, coherence 1). Read: [[2]](#ref-2), [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5). Known-item recall 1.0.
- M12 imagined-speech-neural-test-partition-and-artifact-controls (published table, reused). Inclusion rule: how test data are separated from training data, plus the reference to chance. Slot-filled 6,960; keyword matches 309 unique studies (all years). Target time: k-fold or random split 28 of 43; held-out subject 11; chance term 28; test against chance 10 (keyword matches, upper bounds). Read: [[4]](#ref-4), [[8]](#ref-8), [[9]](#ref-9), [[6]](#ref-6), [[5]](#ref-5). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-imagined-speech-from-eeg-using-transfer-learning.bib](decoding-imagined-speech-from-eeg-using-transfer-learning.bib).

1. <a id="ref-1"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9, 135371-135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Target. Published 2021-09-29. [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
2. <a id="ref-2"></a>Chengaiyan, S., Retnapandian, A. S., Anandan, K. “Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals.” *Cognitive Neurodynamics*, 2020, 14(1), 1-19. doi:[10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5). Prior; band-wise EEG coherence and directed connectivity as decoder input; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/identification-of-vowels-in-consonant-vowel-consonant-words-from-speech-imagery-based-eeg-signals) [wiki: pmc-6974026-vowelcvc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6974026-vowelcvc/article.md)
3. <a id="ref-3"></a>Dash, D., Ferrari, P., Wang, J. “Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals.” *Frontiers in Neuroscience*, 2020, 14, 290. doi:[10.3389/fnins.2020.00290](https://doi.org/10.3389/fnins.2020.00290). Prior; ImageNet-pretrained CNNs on MEG scalograms for imagined phrases; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals) [wiki: doi-10.3389-fnins.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2020.00290/article.md) [wiki: pmc-7154084-megphrases](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7154084-megphrases/article.md) [wiki: doi-10.3389-fnhum.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2020.00290/article.md)
4. <a id="ref-4"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; the ASU dataset and the target's main comparator; random 10-fold cross-validation over whole trials. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
5. <a id="ref-5"></a>Tates, A., Matran-Fernandez, A., Halder, S., Daly, I. “Unpacking the Success of Riemannian Tangent Space Decoding for Speech Imagery.” *IEEE MetroXRAINE 2026 (in press)*, 2026. <https://repository.essex.ac.uk/43678/> Later; trial-grouped re-evaluation of the ASU data (M12). [later] [wiki: essex-43678-riemann](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/essex-43678-riemann/article.md)
6. <a id="ref-6"></a>Saha, P., Fels, S. “Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG.” *Proc. AAAI Conference on Artificial Intelligence*, 2019, 33, 10019-10020. doi:[10.1609/aaai.v33i01.330110019](https://doi.org/10.1609/aaai.v33i01.330110019). arXiv:[1904.04352](https://arxiv.org/abs/1904.04352). Prior; ASU dataset; channel covariance into CNN and LSTM; one 80/20 split. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg) [wiki: arxiv-1904.04352](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04352/article.md)
7. <a id="ref-7"></a>Jhilal, S., Martin, S., Giraud, A. “Transfer Learning from ImageNet for MEG-Based Decoding of Imagined Speech.” *IEEE International Symposium on Biomedical Imaging (ISBI)*, 2026. arXiv:[2601.15909](https://arxiv.org/abs/2601.15909). Later; pretrained versus randomly initialised backbone on MEG imagined speech (M03). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transfer-learning-from-imagenet-for-meg-based-decoding-of-imagined-speech) [wiki: arxiv-2601.15909](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.15909/article.md) [wiki: arxiv-2601.15909-imgmeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.15909-imgmeg/article.md)
8. <a id="ref-8"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG.” *IEEE Austria International Biomedical Engineering Conference (AIBEC 2019); arXiv preprint*, 2020. arXiv:[2003.09374](https://arxiv.org/abs/2003.09374). Prior; same group; ASU in vs cooperate; the target's ref. [22]. [wiki: arxiv-2003.09374](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.09374/article.md)
9. <a id="ref-9"></a>Singh, A., Gumaste, A. “Decoding Imagined Speech and Computer Control using Brain Waves.” *arXiv preprint*, 2019. arXiv:[1911.04255](https://arxiv.org/abs/1911.04255). Prior; ASU dataset, all four tasks; not cited by the target. [wiki: arxiv-1911.04255](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04255/article.md)

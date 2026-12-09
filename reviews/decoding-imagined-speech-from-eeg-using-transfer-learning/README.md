# Decoding Imagined Speech From EEG Using Transfer Learning

Jerrin Thomas Panachakel, Ramakrishnan Angarai Ganesan. IEEE Access 9:135371-135383, 2021 (published 29 September 2021). [doi:10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued, paced imagery of the prompt; no user training | Prompted imagery |  | ● Standard (ASU dataset protocol (Nguyen et al. 2017).) |
| M02 Teacher signal | Class labels, cross-entropy | Class labels |  | ● Standard (No auxiliary training target.) |
| M03 Train / calibrate | Frozen ImageNet ResNet50 + 2 dense layers; 17 overlapping 1-s training windows | Training from scratch; of 58 prior | 57 of 58 | ● Standard (Image-pretrained backbone in 1 of 58 priors (Dash et al. 2020, MEG), 0 of 47 scalp EEG; the authors cite cross-subject CNN pretraining (Cooney et al. 2019); window or augmentation term in 14 of 58 (15 not determined); no random-initialisation arm; augmentation arm also has 17 times more updates.) |
| M04 Use-time act | Cued imagined speech; cue on screen | Cued imagined speech |  | ● Standard (Cue on screen through the analysed interval (Nguyen et al. 2017).) |
| M05 Sensing | 64-channel scalp EEG, 256 Hz, 8-70 Hz | Scalp EEG |  | ● Standard (Gamma best band; EMG range retained.) |
| M06 Decoding | Band-wise MPC and MSC packed into 64×64×3 → frozen ResNet50 → dense layers | Per-channel features; of 58 prior | 50 of 58 | ● Standard (Cross-channel input in 8 of 58 priors (covariance 6, coherence 1, covariance and cross-correlation 1), 0 unclassified; MSC input precedes it (Chengaiyan et al.); MPC input in none; no ablation of the image.) |
| M07 Runtime aids | None (closed set of 2 or 3 prompts) | No lexicon |  | ● Standard (Closed-set classification.) |
| M08 Output | Class label | Class label |  | ● Standard (Softmax over 2 or 3 prompts.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cued prompt identity | Cue as reference |  | ● Standard (Dataset labels.) |
| M12 Evaluation | Per-subject 10-fold CV over whole trials, 15% validation, kappa; no test against chance | CV or random split; of 58 prior | 28 of 58 | ● Standard (8 of the 28 also name a held-out-subject test; 15 not determined. Comparator rows mistranscribed or duplicated (Tables 3-6); chance untested.) |
| M13 Hardware & limits | Offline; about 4 min training on one GPU | Offline |  | ● Standard (Timing excludes feature extraction.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06), band-wise mean phase coherence (MPC) and magnitude-squared coherence (MSC) packed as an image for a frozen ImageNet ResNet50, and training (M03), with 17 overlapping windows per trial. Neither is ahead: cross-channel input precedes it in 8 of 58 prior decoders, coherence among them [[2]](#ref-2), and ImageNet weights precede it on MEG [[3]](#ref-3); no run isolates either, so both stay standard. "Superior ... on every subject" (Sec. VII) rests on comparator rows from other partitions, some mistranscribed (Tables 3-6). The main confound is the dataset: the word cue stays on screen during imagery [[4]](#ref-4), and a [later] trial-grouped re-analysis of pairwise tasks finds only short versus long above chance, separable by duration-linked muscle (one participant) and posterior low-frequency signals (another) [[5]](#ref-5). The augmentation ablation (Fig. 5) also changes the number of updates, so it does not show that windows add information; evaluation (M12) is standard.

## Against the field, component by component

### M06 Processing: connectivity image into a frozen ResNet50

**Usual approach:** Per-channel features: 50 of 58 prior decoders feed no cross-channel estimator; the other 8 use channel covariance [[4]](#ref-4), [[6]](#ref-6), cross-correlation or band-wise coherence [[2]](#ref-2) (Appendix).

**State of the art:** Tates et al. (2026) [later], same dataset, pairwise subsets (vowels /i/ vs /u/; short words in vs out), covariance tangent space + logistic regression, trial-grouped folds: near chance except short versus long, median about 0.75 [[5]](#ref-5).

The authors note that earlier work used channel cross-covariance (Sec. I), so their first-use claim narrows to MPC and MSC, and MSC fails: Chengaiyan et al. fed band-wise coherence to RNN and DBN decoders, online in 2019 [[2]](#ref-2), uncited. No prior feeds MPC (Appendix); it is shown on one dataset. No run sets the image against MPC alone, MSC alone or covariance; ablation covers bands only, for one task (Fig. 11). Gamma (30-70 Hz) scores highest (Sec. V), where Tates et al. read high-weight edge features above 40 Hz as muscle [[5]](#ref-5). Verdict: standard.

### M03 Training: frozen ImageNet weights and window augmentation

**Usual approach:** Training from scratch: 1 of 58 priors uses an image-pretrained backbone, on MEG [[3]](#ref-3); the authors cite cross-subject CNN pretraining (Sec. I). 14 of 58 name overlapping windows or augmentation (keyword matches, 15 not determined, Appendix); Nguyen et al. cut three overlapping 2-s epochs per trial of this dataset [[4]](#ref-4).

**State of the art:** Jhilal et al. (2026) [later], MEG, 21 participants pooled, trial-grouped 10-fold, partial fine-tuning: pretrained ResNet-18 against random initialisation, 3-class vowels 60.6% against 53.3% (chance 33%; balanced accuracy) [[7]](#ref-7).

The "first" claim holds for EEG (Sec. I; 0 of 47 scalp-EEG priors, Appendix), not as worded in Sec. VII ("imagined prompts"), which Dash et al. precede on MEG [[3]](#ref-3). Without a random-initialisation arm, the value of ImageNet features is unmeasured. Without augmentation, accuracy is about 48-57% against 50% chance (Fig. 5), which the authors attribute to fewer training data (Sec. V); under a 100-epoch cap with patience 30 (Sec. IV-D), the augmented arm also gets 17 times more updates per epoch (inference). Verdict: standard.

### M12 Evaluation: comparator rows and chance

**Usual approach:** A cross-validation or random-split term, 28 of 58 priors (keyword matches, upper bound; 8 also name a held-out-subject test; 15 not determined; Appendix).

**State of the art:** Tates et al. (2026) [later], same dataset, pairwise tasks: pooled medians 0.74 with trial-grouped folds against 0.89 stratified, 0.55 after imagery ends; grouped decoding stays above chance [[5]](#ref-5).

Table 3 lists S2 as 70.8 ± 7.8 where Nguyen et al. give 70.0 ± 7.8 [[4]](#ref-4). The Saha and Fels short-word row (Table 4) repeats the first six of their vowel values (Table 5); the source shows those tasks only as bars, from one 80/20 split [[6]](#ref-6). Table 6 gives S10 and S14 for the authors' wavelet DNN, whose cited version excludes S10 and S14 (80 trials each) [[8]](#ref-8). Chance appears only in kappa (Eq. 3) and as dashed lines; no test against it. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued, paced imagery of the prompt; no user training | Prompted imagery | – | standard |
| M02 Training-only supervision | Class labels, cross-entropy | Class labels | – | standard |
| M03 Training and adaptation | Frozen ImageNet ResNet50 + 2 dense layers; 17 overlapping 1-s training windows | Training from scratch; of 58 prior (confirmed 57) | MEG vowels, pretrained vs random init 60.6% vs 53.3% [[7]](#ref-7) [later] | standard |
| M04 Use-time action | Cued imagined speech; cue on screen | Cued imagined speech | – | standard |
| M05 Sensors | 64-channel scalp EEG, 256 Hz, 8-70 Hz | Scalp EEG | – | standard |
| M06 Processing and decoding | Band-wise MPC and MSC packed into 64×64×3 → frozen ResNet50 → dense layers | Per-channel features; of 58 prior (confirmed 50) | Same data, pairwise, grouped folds: only short vs long above chance, about 0.75 [[5]](#ref-5) [later] | standard |
| M07 Lexicon and LM | None (closed set of 2 or 3 prompts) | No lexicon | – | standard |
| M08 Output | Class label | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cued prompt identity | Cue as reference | – | standard |
| M12 Evaluation | Per-subject 10-fold CV over whole trials, 15% validation, kappa; no test against chance | CV or random split; of 58 prior (pattern match 28) | Same data, pairwise tasks: trial-grouped vs stratified folds 0.74 vs 0.89 [[5]](#ref-5) [later] | standard |
| M13 Device and cost | Offline; about 4 min training on one GPU | Offline | – | standard |

## Where the claims outrun the evidence

- "Superior" (Sec. VII) against "comparable" (Sec. I), on comparators from other partitions (Table 3; Table 6).
- Table 7 counts 1,200 trials per short-word and 1,600 per vowel prompt (Fig. 6 swaps them): 200 per participant, against 100 per prompt per session [[4]](#ref-4) (inference).
- Short versus long is explained by word complexity (Sec. V), and the authors grant that prompt length discriminates (Sec. VI); duration and the on-screen cue explain it without inner speech [[5]](#ref-5).

## What the field needs next

- M06: the image against MPC, MSC and covariance alone on the same folds.
- M03: frozen, fine-tuned and random backbones; augmentation at a matched number of updates.
- M12: trial-grouped folds, a post-imagery window and a test against chance [[5]](#ref-5).

## Questions for the authors

- Were validation windows drawn from trials with other windows in training?
- Where do the Saha and Fels short-word and wavelet-DNN S10 and S14 values come from?
- How many epochs ran without augmentation?

## Appendix: literature search

Shared setting for all topics: decoders of imagined, covert, inner or silent speech from human electrophysiological recordings (scalp EEG, MEG, ECoG, depth or intracortical). Target first public 2021-09; prior before 2021-03, [concurrent] 2021-03 to 2022-03. Search of all papers up to 2022 or undated (stage and electrophysiology terms each at least 3 times in the main text), plus every decoder the target cites: 444 decisions, each include or exclude, 0 unclassified; 58 unique prior studies (47 scalp EEG). 43 have source text. 14 cited decoders are known from the target's Table 1 and Sec. I (García et al. 2012; Brigham and Kumar 2010; Sereshkeh et al. 2017, two papers; Cooney et al. 2018 and 2019; García-Salinas et al. 2019; Balaji et al. 2017; Jahangiri et al. 2017, 2018 and 2019; Koizumi et al. 2018; Zhang et al. 2020; Zhao and Rudzicz 2015), and Qureshi et al. 2018 (doi:10.1109/TBME.2017.2786251) from its abstract and the account in Alsaleh 2019; these 15 count where that source gives the design and as not determined otherwise. Excluded: 173 [later], 15 [concurrent], 46 reviews or commentaries (the same group's 2021-04 review among them), 36 without a speech-imagery decoder, 32 overt-only, 19 perception-only, 20 non-electrophysiological, 4 attempted speech of impaired participants, 3 datasets without a decoder, others off task; versions merged. Same-group priors: [[8]](#ref-8) and the INDICON 2019 wavelet decoder on KARA ONE, which the target cites; the group's EMBC 2021 paper on phase synchronization, also cited, is [concurrent]. ASU priors: [[4]](#ref-4), [[6]](#ref-6), [[9]](#ref-9), [[8]](#ref-8) and a 2020 report by Singh and Gumaste; [later] ASU work: [[5]](#ref-5) and a 2026 study reporting ASU only as training fit. Keyword counts cover the main text of the 43 with source text and are upper bounds. Known-item recall of the population: 1.0, 11 of 11 imagined-speech decoders cited by the target that have source text.

- M03 imagenet-pretrained-vision-backbone-neural-speech. Inclusion rule: decoders that initialize a backbone pretrained on natural images, frozen or fine-tuned, on any neural signal. Slot-filled 1,526; keyword matches 8 unique studies (all years). Target time: image-pretrained backbone 1 of 58 (Dash et al. [[3]](#ref-3), MEG), 0 unclassified; ImageNet term 3 of 43, 2 of them only in related work or citations; scalp EEG 0 of 47. Read: [[3]](#ref-3), [[7]](#ref-7). Known-item recall 1 of 1 (Dash et al.).
- M03 neural-signal-training-augmentation. Inclusion rule: perturbing or cropping real training recordings; overlapping windows from training trials count. Slot-filled 1,526; keyword matches 45 unique studies (all years). Target time: window or augmentation term 14 of 58 (11 scalp EEG), 15 not determined. Read: [[4]](#ref-4), [[5]](#ref-5). Known-item recall 1 of 1 (Nguyen et al.).
- M06 imagined-speech-eeg-connectivity-feature-decoder. Inclusion rule: connectivity estimators fed to the decoder; channel covariance and cross-correlation count here, as the target counts covariance (Sec. I). Slot-filled 7,345; keyword matches 21 unique studies (all years). Target time: cross-channel input 8 of 58, 0 unclassified: covariance in 6 (Nguyen et al. 2017; Saha and Fels 2019 and two further Saha et al. 2019 papers; Singh and Gumaste 2019 and 2020), band-wise coherence in 1 (Chengaiyan et al.), covariance and cross-correlation in 1 (Qureshi et al. 2018); 12 further connectivity-term matches do not feed the decoder; the 14 cited decoders use per-channel features (target Table 1). Read: [[2]](#ref-2), [[6]](#ref-6), [[4]](#ref-4), [[9]](#ref-9), [[5]](#ref-5). Known-item recall 4 of 4 (the covariance decoders the target names).
- M12 imagined-speech-neural-test-partition-and-artifact-controls. Inclusion rule: how test data are separated from training data, plus the reference to chance. Slot-filled 6,960; keyword matches 309 unique studies (all years). Target time: cross-validation or random-split term 28 of 58 (8 also name a held-out subject); held-out subject 11; chance term 28; test against chance 10; 15 not determined (keyword matches, upper bounds). Read: [[4]](#ref-4), [[8]](#ref-8), [[9]](#ref-9), [[6]](#ref-6), [[5]](#ref-5). Known-item recall 0.67, 2 of 3 (the target's comparators; the 80/20 split of Saha and Fels carries no split keyword); population recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9, 135371-135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Target. Published 2021-09-29. [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
2. <a id="ref-2"></a>Chengaiyan, S., Retnapandian, A. S., Anandan, K. “Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals.” *Cognitive Neurodynamics*, 2020, 14(1), 1-19. doi:[10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5). Prior; band-wise EEG coherence and directed connectivity as decoder input; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/identification-of-vowels-in-consonant-vowel-consonant-words-from-speech-imagery-based-eeg-signals) [wiki: pmc-6974026-vowelcvc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6974026-vowelcvc/article.md)
3. <a id="ref-3"></a>Dash, D., Ferrari, P., Wang, J. “Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals.” *Frontiers in Neuroscience*, 2020, 14, 290. doi:[10.3389/fnins.2020.00290](https://doi.org/10.3389/fnins.2020.00290). Prior; ImageNet-pretrained CNNs on MEG scalograms for imagined phrases; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals) [wiki: doi-10.3389-fnins.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2020.00290/article.md) [wiki: pmc-7154084-megphrases](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7154084-megphrases/article.md) [wiki: doi-10.3389-fnhum.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2020.00290/article.md)
4. <a id="ref-4"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; the ASU dataset and the target's main comparator; random 10-fold cross-validation over whole trials. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
5. <a id="ref-5"></a>Tates, A., Matran-Fernandez, A., Halder, S., Daly, I. “Unpacking the Success of Riemannian Tangent Space Decoding for Speech Imagery.” *IEEE MetroXRAINE 2026 (in press)*, 2026. <https://repository.essex.ac.uk/43678/> Later; trial-grouped re-evaluation of the ASU data, pairwise tasks (M06, M12); deposited 2026-08-03. [later] [wiki: essex-43678-riemann](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/essex-43678-riemann/article.md)
6. <a id="ref-6"></a>Saha, P., Fels, S. “Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG.” *Proc. AAAI Conference on Artificial Intelligence*, 2019, 33, 10019-10020. doi:[10.1609/aaai.v33i01.330110019](https://doi.org/10.1609/aaai.v33i01.330110019). arXiv:[1904.04352](https://arxiv.org/abs/1904.04352). Prior; ASU dataset; channel covariance into CNN and LSTM; one 80/20 split. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg) [wiki: arxiv-1904.04352](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04352/article.md)
7. <a id="ref-7"></a>Jhilal, S., Martin, S., Giraud, A. “Transfer Learning from ImageNet for MEG-Based Decoding of Imagined Speech.” *IEEE International Symposium on Biomedical Imaging (ISBI)*, 2026. arXiv:[2601.15909](https://arxiv.org/abs/2601.15909). Later; pretrained versus randomly initialised backbone on MEG imagined speech (M03). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transfer-learning-from-imagenet-for-meg-based-decoding-of-imagined-speech) [wiki: arxiv-2601.15909](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.15909/article.md) [wiki: arxiv-2601.15909-imgmeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.15909-imgmeg/article.md)
8. <a id="ref-8"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG.” *IEEE Austria International Biomedical Engineering Conference (AIBEC 2019); arXiv preprint*, 2020. arXiv:[2003.09374](https://arxiv.org/abs/2003.09374). Prior; same group; ASU in vs cooperate; the target's ref. [22]. [wiki: arxiv-2003.09374](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.09374/article.md)
9. <a id="ref-9"></a>Singh, A., Gumaste, A. “Decoding Imagined Speech and Computer Control using Brain Waves.” *arXiv preprint*, 2019. arXiv:[1911.04255](https://arxiv.org/abs/1911.04255). Prior; ASU dataset, all four tasks; not cited by the target. [wiki: arxiv-1911.04255](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04255/article.md)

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
- [`components/M03/imagenet-pretrained-vision-backbone-neural-speech.csv`](../../components/M03/imagenet-pretrained-vision-backbone-neural-speech.csv): M03 topic "imagenet-pretrained-vision-backbone-neural-speech", every candidate paper with its decision (1526 slot-filled, 8 pattern match, usual design in 5, 3 read in full)
- [`components/M03/neural-signal-training-augmentation.csv`](../../components/M03/neural-signal-training-augmentation.csv): M03 topic "neural-signal-training-augmentation", every candidate paper with its decision (1526 slot-filled, 45 pattern match, usual design in 12, 2 read in full)
- [`components/M06/imagined-speech-eeg-connectivity-feature-decoder.csv`](../../components/M06/imagined-speech-eeg-connectivity-feature-decoder.csv): M06 topic "imagined-speech-eeg-connectivity-feature-decoder", every candidate paper with its decision (7345 slot-filled, 21 pattern match, usual design in 3, 1 read in full)
- [`components/M12/imagined-speech-neural-test-partition-and-artifact-controls.csv`](../../components/M12/imagined-speech-neural-test-partition-and-artifact-controls.csv): M12 topic "imagined-speech-neural-test-partition-and-artifact-controls", every candidate paper with its decision (6960 slot-filled, 309 pattern match, usual design in 14, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/) (2021). Tattoo-like electrodes (M05) and 10-h wear tests (M13) are standard; 92.64% on 110 words is tenfold CV, no participant count or held-out session (M12, behind); all-weather rests on 4-8 word subsets.
- [Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication](../decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication/) (2021). Metric-learning decoder (M06) and word addition (M03) are standard: the authors' 2020 Siamese+k-NN did the former, cited work the latter; the spectral input's own effect is unquantified.
- [EMA2S: An End-to-End Multimodal Articulatory-to-Speech System](../ema2s-an-end-to-end-multimodal-articulatory-to-speech-system/) (2021). Speech-latent target (M02) has a 2017 precedent and small, mixed gains with no spread reported; spectrogram-loss-only end-to-end loses to WORLD (M06); a preference test replaces listener transcription (M12).
- [High-performance brain-to-text communication via handwriting](../high-performance-brain-to-text-communication-via-handwriting/) (2021). Attempted handwriting (M04) is a new text-entry action, shown in one participant; label timing (M02) and decoder (M06) are standard and untested against alternatives.
- [Neuroprosthesis for decoding speech in a paralyzed person with anarthria](../neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria/) (2021). Sentence decoding from a person who cannot speak holds for 50 words and one participant; the decoder is standard for 2021, and an LM restricted to the test vocabulary drives the gain.
- [Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity](../real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi/) (2021). Closed-loop sEEG word synthesis (M06) and audible-to-imagined transfer (M04) are standard; one participant; imagined output gets no word-content test (M12 behind Martin 2014).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# EEG-Based Speech Decoding: A Novel Approach Using Multi-Kernel Ensemble Diffusion Models

Soowon Kim, Ha-Na Jo, Eunyeong Ko. 13th International Conference on Brain-Computer Interface (BCI), 2025. [doi:10.1109/BCI65088.2025.10931652](https://doi.org/10.1109/BCI65088.2025.10931652) · [arXiv:2411.09302](https://arxiv.org/abs/2411.09302)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued overt speech, 12 words or phrases plus rest, 22 participants | Cued speech of a closed word set |  | ● Standard (Corpus of Lee et al., as in Diff-E.) |
| M02 Teacher signal | L1 reconstruction through a conditional autoencoder per branch, weight 0.1 | Class labels; reconstruction terms in the Diff-E line |  | ● Standard (Taken from Diff-E.) |
| M03 Train / calibrate | Not stated whether per participant or pooled | Per-participant training |  | ✕ Not reported (Training unit and the span of the ± values are not stated (Sec. II-D; Table I).) |
| M04 Use-time act | Overt speech | Instructed speech condition |  | ● Standard (Overt speech; the imagined condition of the same participants is not used.) |
| M05 Sensing | 64-channel EEG, high-gamma band during speaking | Multichannel scalp EEG |  | ● Standard (No control for articulatory muscle activity in the high-gamma band (Sec. II-E-2).) |
| M06 Decoding | Three DDPM-autoencoder-classifier branches, kernels 51, 101, 201; averaged outputs | Single DDPM-autoencoder-classifier (Diff-E); earlier diffusion EEG decoders | 1 of 1 | ● Standard (The ensemble is never compared with a single branch (Tables I-II).) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed-set classifier.) |
| M08 Output | One of 13 classes | Class label |  | ● Standard (Closed set of 13.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue labels | Cue-defined classes |  | ● Standard (Corpus labels.) |
| M12 Evaluation | One fixed-seed 20% split; no test, no chance level | Cross-validation in the same laboratory's earlier decoders |  | ▼ Behind (Three of four earlier same-laboratory word decoders cross-validate [@lee2021eegtransformer; @lee2021dal; @lee2021dml]; Diff-E used the same single split. No held-out session or participant; epoch selection unstated.) |
| M13 Hardware & limits | Offline analysis | Offline analysis |  | – Not applicable (Offline study.) |

</details>

## Verdict

The ensemble's 85.47% on 13-class overt-speech EEG from 22 participants (Table I) [[1]](#ref-1) has no matched comparator, then or now: the authors' runs of earlier methods reach at most 57.06% (Lee et al.), and the published overt results on this word set, 59.9% from 7 participants [[2]](#ref-2) and 49.5% from 9 with five-fold cross-validation [[3]](#ref-3), use other people and protocols (Appendix). The decoder (M06) is standard: its diffusion-plus-autoencoder core is Diff-E's, and the new element, averaging three branches with kernel sizes 51, 101 and 201, is never compared with one branch (Table II). The 28.41-point lead over Lee et al. is therefore unassigned between Diff-E's design and the ensemble<!--calc-->. The strongest confound is the signal: the classifier learns from high-gamma EEG recorded while participants speak aloud (§II-E-2), a band suspected of muscle contamination even in imagined speech [[4]](#ref-4), with no control for articulation. Evaluation (M12) is behind: three of four earlier word decoders from the same laboratory cross-validate [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6), and no session or participant is held out, so "robustness and generalization" (§III) is asserted, not measured.

## Against the field, component by component

### M06 Decoding: ensemble of multi-kernel diffusion branches

**Usual approach:** Before this paper the one dated diffusion decoder for EEG was Diff-E (2023) [[7]](#ref-7), a single DDPM with a conditional autoencoder and a linear classifier on its latent; 0 of 1 earlier diffusion EEG decoders ensembled branches (Appendix). This paper averages three such branches (§II-C); its loss weight of 0.1, schedule, 500 epochs and 20% test split repeat Diff-E's [[7]](#ref-7).

**State of the art:** On this overt word set the paper's 85.47% (2024) is the highest reported, but the other results, 59.9% and 49.5%, come from other participants and protocols (Appendix). The [later] MultiDiffNet (2025) tests a Diff-E-type decoder on imagined speech, where its own ablation scores higher without the DDPM, 13.76% against 11.62% on unseen subjects and 19.22% against 15.55% on seen ones [[8]](#ref-8).

Table II removes the DDPMs (68.12%) or the DDPMs and the decoder (55.89%) from all three branches at once; no row reports one branch or several seeds of one kernel size. So the abstract's "significantly outperforms individual models" has no row behind it, and crediting the gain to "the ensemble of DDPMs with varying kernel sizes" (§III) is untested. What Table II does show is Diff-E's ablation again: removing the diffusion stage costs 17.35 points here (20% relative), against 14.04 points on imagined speech of the same participants [[7]](#ref-7)<!--calc-->. The authors themselves cite earlier multi-scale EEG decoders (§I), so what is new is putting multi-scale kernels on Diff-E. Verdict: standard, because that departure is never measured (Table II).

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

- Muscle activity (M05). The decoder sees high-gamma EEG recorded while the words are spoken; the sole safeguard is unnamed "automatic methods" for EMG removal (§II-E-2). A review of EEG speech decoding cites studies showing that high-gamma EEG activity can be muscular even in imagined speech [[4]](#ref-4). With no lower-band result, no EMG reference and no comparison with the imagined condition of the same participants [[7]](#ref-7), the 85.47% is not shown to be cortical, and the aim of helping people with speech impairments (Abstract) does not follow. The same laboratory asserted for this word set that EMG removal leaves only brain activity, without an EMG reference test; its overt and imagined accuracies on the same 9 participants, 49.5% against 35.07%, fit either source [[3]](#ref-3).
- "Significantly" (Abstract; §III) rests on means and standard deviations with no test, and no chance level is stated (7.7% for 13 balanced classes)<!--calc-->.
- Table II's last row beats EEGNet on accuracy (55.89% against 42.73%) but trails it on AUC (72.34% against 81.00%) (Table I); Diff-E's matching row printed an AUC below 50% beside 47.01% accuracy [[7]](#ref-7).
- "Robustness and generalization" (§III) rest on one random 20% split with a fixed seed, no held-out session or participant and no described validation set (§II-D). Diff-E used the same split, and its released script keeps the best test-set epoch [[7]](#ref-7); the other three earlier word decoders from the laboratory cross-validate, the best comparable being EEG-Transformer on this word set (Appendix).
- Whether the Table I baselines were retrained on this split is not stated (§III).

## What the field needs next

- M06: report each kernel size alone and a three-seed ensemble of one kernel size on the same split.
- M05: rerun the decoder below the gamma band, with EMG reference channels regressed out, and on the imagined condition of the same participants.
- M12: five-fold cross-validation with validation-selected epochs, per-participant accuracy against chance, and a held-out-participant test.

## Questions for the authors

- What do single branches (kernel 51, 101 or 201) and a three-seed ensemble of one kernel size score?
- Is each model trained per participant or pooled, and do the ± values span participants?
- Which epoch is reported, how was it chosen, and do accuracy and AUC come from the same epoch?
- Which EMG removal was used, and what remains without the gamma band?
- Will the code be released?

## Appendix: literature search

Setting: diffusion models inside EEG decoders of any task (M06), as in the topic table. Target first public 2024-11 (arXiv v1); prior before 2024-05, [concurrent] 2024-05 to 2025-05, [later] after 2025-05.

**M06 diffusion-model-eeg-decoding** (topic table, appended). Inclusion rule: EEG decoding studies (classification, text or speech decoding) that train a denoising diffusion model as part of the decoder, jointly with a classifier, as a feature learner or to generate training samples; diffusion used only to synthesize EEG, reviews and non-generative uses of "diffusion" are excluded; versions count once. Counts: slot-filled 7,345 unique studies; pattern match 13 unique studies. Merged by title, with the target's reference list screened by the same rule: 10 included studies, of which 1 prior (Diff-E [[7]](#ref-7)), 1 of unresolved date (generated-sample augmentation, no source text), 2 [concurrent] and 5 [later] besides the target; the target's references 22 to 24 are diffusion models without EEG and are excluded. Usual design at the target's time: one DDPM with a conditional autoencoder and a latent classifier, 1 of 1 dated prior (confirmed); ensembles of diffusion branches, 0 of 1. Known-item recall 1.0 (Diff-E and the target are both among the keyword matches). Read at the passages with the cited values: [[7]](#ref-7) (Secs. 3-4, Tables 1-2), [[8]](#ref-8) (Tables 1, 17).

**Overt-speech results on this word set.** Seven other studies use the same Korea University words, found by its ethics approval number or word list across all source texts and by citation: Diff-E (imagined, 22 participants); EEG-Transformer (overt 49.5% and imagined 35.07%, 9 participants, five-fold cross-validation) [[3]](#ref-3); the 2019 study (overt 59.9%, 7 participants, 12 words, as described in a [concurrent] paper [[9]](#ref-9)) [[2]](#ref-2); imagined-speech decoders with 16 and 9 participants; a spoken-to-imagined transfer study with 7; and a voice-reconstruction study. None reports overt-speech accuracy for the 22 participants.

**M12 split and repetition** (no topic table). Yardstick: best comparable work, the same laboratory's earlier EEG word decoders, read at the passages giving their protocols: EEG-Transformer, five-fold cross-validation on this word set [[3]](#ref-3); DAL, five-fold cross-validation repeated four times on four words of other recordings [[5]](#ref-5); deep metric learning, five-fold cross-validation on public word sets [[6]](#ref-6); Diff-E, one fixed-seed 20% split on this word set [[7]](#ref-7). Three of four cross-validate, which meets the rule of at least three earlier works with the best (EEG-Transformer) read; none holds out a session or participant.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, S., Jo, H., Ko, E. “EEG-Based Speech Decoding: A Novel Approach Using Multi-Kernel Ensemble Diffusion Models.” *2025 13th International Conference on Brain-Computer Interface (BCI)*, 2025. doi:[10.1109/BCI65088.2025.10931652](https://doi.org/10.1109/BCI65088.2025.10931652). arXiv:[2411.09302](https://arxiv.org/abs/2411.09302). Target. Fixed version arXiv:2411.09302v1 (14 Nov 2024). [wiki: arxiv-2411.09302](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.09302/article.md)
2. <a id="ref-2"></a>Lee, S., Lee, M., Lee, S. “EEG Representations of Spatial and Temporal Features in Imagined Speech and Overt Speech.” *Pattern Recognition (ACPR 2019), Lecture Notes in Computer Science*, 2020, 387–400. doi:[10.1007/978-3-030-41299-9_30](https://doi.org/10.1007/978-3-030-41299-9_30). Prior (same laboratory); value taken from its description in Duraisamy et al.
3. <a id="ref-3"></a>Lee, Y., Lee, S. “EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech.” *arXiv preprint; 10th International Winter Conference on Brain-Computer Interface (2022)*, 2021. arXiv:[2112.09239](https://arxiv.org/abs/2112.09239). Prior (same group, same word set); M12 yardstick. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech) [wiki: arxiv-2112.09239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.09239/article.md)
4. <a id="ref-4"></a>Panachakel, J. T., Ramakrishnan, A. G. “Decoding Covert Speech From EEG-A Comprehensive Review.” *Frontiers in Neuroscience*, 2021, 15, 642251. doi:[10.3389/fnins.2021.642251](https://doi.org/10.3389/fnins.2021.642251). Review; high-gamma EEG and muscle artifacts. [wiki: doi-10.3389-fnins.2021.642251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2021.642251/article.md) [wiki: pmc-8116487-coverteeg-review](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8116487-coverteeg-review/article.md)
5. <a id="ref-5"></a>Lee, D., Kim, S., Lee, S. “DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder.” *arXiv preprint*, 2021. arXiv:[2107.07064](https://arxiv.org/abs/2107.07064). Prior (same laboratory); M12 yardstick. [wiki: arxiv-2107.07064](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.07064/article.md) [wiki: arxiv-2107-07064-dal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107-07064-dal/article.md)
6. <a id="ref-6"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363–1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Prior (same laboratory); M12 yardstick. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
7. <a id="ref-7"></a>Kim, S., Lee, Y., Lee, S., Lee, S. “Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG.” *Proc. Interspeech 2023*, 2023, 1159–1163. doi:[10.21437/Interspeech.2023-1381](https://doi.org/10.21437/Interspeech.2023-1381). arXiv:[2307.14389](https://arxiv.org/abs/2307.14389). Prior (same group); deciding prior for M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg) [wiki: arxiv-2307.14389](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.14389/article.md) [wiki: arxiv-2307-14389-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307-14389-diffe/article.md) [wiki: isca-kim23g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g_interspeech/article.md) [wiki: isca-kim23g-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g-diffe/article.md)
8. <a id="ref-8"></a>Zhang, M., Shapovalenko, K., Shao, Y., Guo, E., Pradhan, P. “MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding.” *arXiv preprint*, 2025. arXiv:[2511.18294](https://arxiv.org/abs/2511.18294). Later diffusion EEG decoder tested on held-out subjects. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multidiffnet-a-multi-objective-diffusion-framework-for-generalizable-brain-decoding) [wiki: arxiv-2511.18294](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294/article.md) [wiki: arxiv-2511-18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-18294-multidiff/article.md) [wiki: arxiv-2511.18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294-multidiff/article.md)
9. <a id="ref-9"></a>Duraisamy, S., Dubiel, M., Rekrut, M., Leiva, L. A. “Transfer Learning for Covert Speech Classification Using EEG Hilbert Envelope and Temporal Fine Structure.” *arXiv preprint*, 2025. arXiv:[2502.04132](https://arxiv.org/abs/2502.04132). Describes the ACPR 2019 overt-speech result. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transfer-learning-for-covert-speech-classification-using-eeg-hilbert-envelope-and-temporal-fine-) [wiki: arxiv-2502.04132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.04132/article.md) [wiki: arxiv-2502-04132-covtr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502-04132-covtr/article.md)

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
- [`components/M06/diffusion-model-eeg-decoding.csv`](../../components/M06/diffusion-model-eeg-decoding.csv): M06 topic "diffusion-model-eeg-decoding", every candidate paper with its decision (7345 slot-filled, 13 pattern match, usual design in 3, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

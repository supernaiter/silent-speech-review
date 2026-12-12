# Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals

Hui Zheng, Hai-Teng Wang, Wei-Bang Jiang, Zhong-Tao Chen, Li He, Pei-Yang Lin, Peng-Hu Wei, Guo-Guang Zhao, Yun-Zhe Liu. Advances in Neural Information Processing Systems 37 (NeurIPS 2024), 2024. [doi:10.52202/079017-2542](https://doi.org/10.52202/079017-2542) · [arXiv:2405.11459](https://arxiv.org/abs/2405.11459)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt reading of 61 Chinese words; 15 h per subject for pretraining (12 h of other recordings plus the 3 h of task recordings) | Cued overt word reading trials |  | ● Standard (12 epilepsy patients.) |
| M02 Teacher signal | Word labels for fine-tuning; pretraining without labels | Class labels |  | ● Standard (No audio or text targets.) |
| M03 Train / calibrate | Per-subject VQ autoencoder, then masked code prediction (15 h), then fine-tuning | Labelled-trial training only | 185 of 188 | ▲ Ahead (60.02% without task recordings vs Neuro-BERT 49.51% re-run; +6.4 points over scratch on 12 of 12 subjects.) |
| M04 Use-time act | Overt reading at a visual cue; offline | Cued overt word reading |  | ● Standard (Offline.) |
| M05 Sensing | Top 10 channels by a trained decoder's contribution scores | Data-driven filter before decoding | 14 of 32 | ● Standard (First single-electrode claim pre-empted (Petrosyan 2022); top-10 sets 80% from one electrode.) |
| M06 Decoding | Channels fused per 100 ms patch, Transformer, 61-way head | Multi-channel convolutional or Transformer encoders |  | ● Standard (Carries 10.5 of the 16.9-point lead; not ablated against EEG-Conformer's shared kernel.) |
| M07 Runtime aids | None (closed set of 61 words) | No lexicon or language model |  | ● Standard (Closed-set classification.) |
| M08 Output | One word label per trial | Word label |  | ● Standard (No text or audio output.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted word identity | Prompt identity |  | ● Standard (Labels from the visual prompt.) |
| M12 Evaluation | Per-subject 80/10/10 trial split, six seeds; baselines re-run | Per-subject trial split |  | ● Standard (Test-accuracy tie-break in code.) |
| M13 Hardware & limits | Clinical sEEG; offline | Offline analysis of clinical recordings |  | ● Standard (No real-time test.) |

</details>

## Verdict

At first public (arXiv v1, 2024-05) Du-IN's 62.70% top-1 accuracy on its own 61-word sEEG reading task [[1]](#ref-1) was the best result on that task, 16.9 points above the strongest earlier design re-run on the same splits, EEG-Conformer at 45.82% [[2]](#ref-2), with no earlier published result on the dataset<!--calc-->; today the same group's [later] BrainStratify reaches 66.35% under the same protocol [[3]](#ref-3). Most of that lead, 10.5 of 16.9 points, is already in the encoder trained from scratch (56.29%), and pretraining adds 6.4 more<!--calc-->. Pretraining is ahead by result: even without the task recordings Du-IN reaches 60.02%, 10.5 points above the best earlier masked-modelling design re-run on the same splits, Neuro-BERT at 49.51% [[4]](#ref-4), although label-free sEEG pretraining for speech already existed in the uncited brain2vec [[5]](#ref-5)<!--calc-->. The encoder and the channel selection are standard, and the claim of the first speech decoding from a single sEEG electrode is wrong [[6]](#ref-6). The headline pretraining includes the test trials' recordings; the authors' own ablation without them cuts the gain from 6.4 to 3.7 points, but it also removes three hours of data, so overlap and amount are not separated<!--calc-->.

## Against the field, component by component

### M03 Training: self-supervised pretraining of the neural encoder

**Usual approach:** Of 188 earlier intracranial speech and language decoders (Appendix), 185 train their neural encoder only on labelled trials, as in Moses et al. [[7]](#ref-7); three learn representations without labels first: brain2vec on sEEG [[5]](#ref-5), BrainBERT on sEEG recorded during movie watching [[8]](#ref-8) and the Neural Latent Aligner on ECoG of natural speaking [[9]](#ref-9). Du-IN pretrains each subject's encoder on 15 hours of sEEG, as a vector-quantized autoencoder and then by masked prediction of its codes (Sec. 3.4).

**State of the art:** [later] BrainStratify (2025), 66.35% under the same protocol with the same pretraining plus a multi-codex quantizer [[3]](#ref-3); the [later] NeuroSketch reports up to 70.1% on the same data under its own split and 2.5-s inputs [[10]](#ref-10).

The deciding comparison is with earlier pretrained designs re-run on the same splits: Neuro-BERT, whose mask modelling the authors credit for its lead over EEG-Conformer (Sec. 4.4), reaches 49.51% (Table 2, published version); BrainBERT and Brant reach 7.50% and 12.42%, which the authors blame on channel-level tokens (Sec. 4.4). Du-IN pretrained without any task recording reaches 60.02% (Table 3). BrainBERT itself was built for listening tasks during movie watching [[8]](#ref-8), not produced words. Within Du-IN, pretraining adds 6.4 points on 12 of 12 subjects, paired standard error 1.1 points<!--calc-->. The [concurrent] ECoG pretraining [[11]](#ref-11) does not change this. Verdict: ahead by result; the design was not new, and the baselines are the authors' re-runs (App. C).

### M05 Sensors: channel subset and the single-electrode claim

**Usual approach:** Among 32 earlier speech decoders that use a channel subset (Appendix), the most common design is a data-driven filter before decoding (14 of 32), then anatomical subsets chosen a priori (8). Du-IN keeps electrodes in speech-related regions (Table 1), then the top 10 channels by a trained decoder's contribution scores (Sec. 4.3), an embedded ranking with one earlier instance.

**State of the art:** [later] BrainStratify's label-free channel groups, 66.44% against 66.35% with Du-IN's top-10 channels (2025) [[3]](#ref-3).

Region-based selection lifts accuracy from 30.12% with 109.75 channels to 55.92% with 12.25 (Table 1); this is as consistent with a 110-input model overfitting about 3,000 trials as with anatomy, and a random subset of equal size would separate the two<!--calc-->. The paper's own top-10 sets take 80% of their channels from one electrode (Sec. 4.3), yet Sec. 7 claims the first speech decoding from a single sEEG electrode; Petrosyan et al. had decoded 26 words plus silence at 58% from the 6 channels of one shaft [[6]](#ref-6). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt reading of 61 Chinese words; 15 h per subject for pretraining (12 h of other recordings plus the 3 h of task recordings) | Cued overt word reading trials | – | standard |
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

- **Encoder credit.** The 10.5-point gap to EEG-Conformer is explained by its kernel shared across channels (Sec. 4.4), but no ablation swaps the tokenizer; the encoder stays standard.
- **Code choices.** In the released code, validation ties are broken by test accuracy (run_cls.py:741-746), channels are z-scored over all trials before the split (run_cls.py:167), and the channels "selected according to train-set" (Sec. 4.3) are fixed lists (run_cls.py:421-425). They leave the pretraining ablation intact but make absolute accuracies optimistic.
- **Scope.** The authors limit the result to closed-set decoding of 61 words (Sec. 5); no subject- or block-held-out test is reported (Sec. 4.1-4.2).

## What the field needs next

- **M03:** pretraining without any recording of the test blocks, against pretraining of equal duration that includes them.
- **M05:** channel ranking inside each training fold, against one-shaft and anatomical subsets of equal size.
- **M12:** a block-held-out split.

## Questions for the authors

- Were z-score statistics and channel ranking computed on training trials only, and do test trials share blocks with training trials?
- Why is Petrosyan et al. 2022 not discussed next to the single-electrode claim?

## Appendix: literature search

- **M03 intracranial-speech-decoder-self-supervised-pretraining.** Inclusion rule: human decoders of speech or language (words, phonemes, syllables, sentences, speech acoustics or speech activity; produced, attempted, imagined or perceived) from intracranial recordings (ECoG, sEEG, depth or intracortical electrodes), first public before 2023-11; journal papers dated 2023 without a month are counted as prior; design compared: whether the neural encoder is first trained with a self-supervised or other label-free objective on unlabelled neural recordings, or only on labelled trials; pretrained speech, audio or language models on the stimulus or output side and pseudo-labels from a supervised decoder do not count; reviews, non-decoding analyses and non-speech tasks are excluded; versions merged by title. Counts: slot filled 1,526 unique studies; keyword matches for intracranial recording terms 794 unique studies, of which 185 meet the rule (18 of them dated 2023 without a month), plus 3 prior studies cited by the target or by later papers: 188 studies; 2 further studies first public 2023-11 are [concurrent]. Design labels: 185 of 188 train only on labelled trials (confirmed; studies whose main text has a self-supervised, masked-modelling, contrastive, unlabelled-data, vector-quantization or wav2vec term, 8 unique, were read at the matching passage); 3 of 188 learn representations without labels first: brain2vec (2022-12) [[5]](#ref-5), BrainBERT (2023-02) [[8]](#ref-8), Neural Latent Aligner (2023-07) [[9]](#ref-9); BrainBERT read in full, the other two at the abstract. Neuro-BERT (2022-04) [[4]](#ref-4), a scalp-EEG masked-modelling design re-run by the target, is outside the intracranial count. Works the target cites outside this population: Brant, LaBraM, DeWave, EEG-Conformer and other scalp-EEG or generic models are excluded (not intracranial speech decoders); Population Transformer (2024-06) is [concurrent]. Six further keyword matches in the main text were read at the matching passage: all first public 2025-2026, four of them citing brain2vec. Read in full or at the deciding passage: [[7]](#ref-7), [[8]](#ref-8), [[3]](#ref-3), [[10]](#ref-10). Known-item recall: 1.0 (3 of 3, later self-supervised intracranial speech decoders).
- **M05 neural-speech-channel-subset-selection.** Inclusion rule: decoders of produced, attempted, imagined or covert speech from EEG, MEG, ECoG, sEEG or intracortical recordings that decode from a channel subset smaller than the recorded array, or decode or rank single channels, first public before 2023-11; perception-only decoding, reviews, analyses with no decoder run on the subset, artifact-only channel removal and non-neural sensors are excluded; a hardware-fixed montage is not a subset; versions count once. Counts: slot filled 7,329 unique studies; keyword matches 37 unique studies in study summaries and 410 further records in the main text; prior population at the target's time 32 unique studies (24 from the topic table's 2021-12 population plus 8 first public 2021-12 to 2023-10), 3 of them on sEEG; 9 [concurrent]. Design labels (confirmed, per study): data-driven filter 14, anatomical subset a priori 8, single-channel ranking or decoding 6, wrapper search with the decoder 3, embedded selection from a trained model 1. Read at the deciding passage: [[6]](#ref-6), [[3]](#ref-3). Known-item recall: 1.0 in this population (3 of 3: Angrick et al. 2021, Petrosyan et al. 2022, bioRxiv 2022.08.04.502829); 0.71 in the topic table's earlier run.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zheng, H., Wang, H., Jiang, W., Chen, Z., He, L., Lin, P., et al. “Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals.” *Advances in Neural Information Processing Systems*, 2024, 37, 79996–80033. doi:[10.52202/079017-2542](https://doi.org/10.52202/079017-2542). arXiv:[2405.11459](https://arxiv.org/abs/2405.11459). Target. [wiki: arxiv-2405.11459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.11459/article.md)
2. <a id="ref-2"></a>Song, Y., Zheng, Q., Liu, B., Gao, X. “EEG Conformer: Convolutional Transformer for EEG Decoding and Visualization.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2023, 31, 710–719. doi:[10.1109/TNSRE.2022.3230250](https://doi.org/10.1109/TNSRE.2022.3230250). Prior; strongest baseline in the target's first version, re-run by the target.
3. <a id="ref-3"></a>Zheng, H., Wang, H., Jing, Y., Lin, P., Zhao, H., Chen, W., et al. “BrainStratify: Coarse-to-Fine Disentanglement of Intracranial Neural Dynamics.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2505.20480](https://doi.org/10.48550/arXiv.2505.20480). arXiv:[2505.20480](https://arxiv.org/abs/2505.20480). Later; same group; best result on the 61-word task. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brainstratify-coarse-to-fine-disentanglement-of-intracranial-neural-dynamics) [wiki: arxiv-2505.20480](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.20480/article.md)
4. <a id="ref-4"></a>Wu, D., Li, S., Yang, J., Sawan, M. “Neuro-BERT: Rethinking Masked Autoencoding for Self-Supervised Neurological Pretraining.” *IEEE Journal of Biomedical and Health Informatics*, 2024, 30, 970–980. doi:[10.1109/JBHI.2024.3415959](https://doi.org/10.1109/JBHI.2024.3415959). arXiv:[2204.12440](https://arxiv.org/abs/2204.12440). Prior (arXiv v1 2022-04); scalp-EEG masked-modelling design re-run by the target in its published version.
5. <a id="ref-5"></a>Lesaja, S., Stuart, M., Shih, J. J., Soroush, P. Z., Schultz, T., Manic, M., et al. “Self-Supervised Learning of Neural Speech Representations From Unlabeled Intracranial Signals.” *IEEE Access*, 2022, 10, 133526–133538. doi:[10.1109/ACCESS.2022.3230688](https://doi.org/10.1109/ACCESS.2022.3230688). Prior; self-supervised pretraining on unlabelled sEEG for speech tasks; not cited by the target.
6. <a id="ref-6"></a>Petrosyan, A., Voskoboinikov, A., Sukhinin, D., Makarova, A., Skalnaya, A., Arkhipova, N., et al. “Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes with a compact and interpretable neural network.” *Journal of Neural Engineering*, 2022, 19(6), 066016. doi:[10.1088/1741-2552/aca1e1](https://doi.org/10.1088/1741-2552/aca1e1). Prior (bioRxiv 10.1101/2022.06.07.495084, 2022-06-07); word decoding from one sEEG shaft; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-decoding-from-a-small-set-of-spatially-segregated-minimally-invasive-intracranial-eeg-electro) [wiki: doi-10.1101-2022.06.07.495084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.06.07.495084/article.md)
7. <a id="ref-7"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385(3), 217–227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). Prior; supervised word classifier; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md)
8. <a id="ref-8"></a>Wang, C., Subramaniam, V., Yaari, A. U., Kreiman, G., Katz, B., Cases, I., et al. “BrainBERT: Self-supervised representation learning for intracranial recordings.” *International Conference on Learning Representations (ICLR 2023)*, 2023. doi:[10.48550/arXiv.2302.14367](https://doi.org/10.48550/arXiv.2302.14367). arXiv:[2302.14367](https://arxiv.org/abs/2302.14367). Prior; self-supervised sEEG model on listening tasks; cited and re-run by the target.
9. <a id="ref-9"></a>Cho, C. J., Chang, E., Anumanchipalli, G. “Neural Latent Aligner: Cross-trial Alignment for Learning Representations of Complex, Naturalistic Neural Data.” *Proceedings of the 40th International Conference on Machine Learning, PMLR 202*, 2023, 5661–5676. <https://proceedings.mlr.press/v202/cho23a.html> Prior; label-free ECoG representations of natural speaking; cited by the target.
10. <a id="ref-10"></a>Zhang, G., Yuan, Z., Yang, J., Chen, J., Shen, F., Meng, L., et al. “NeuroSketch: A Practical Design Recipe for Neural Decoding.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2512.09524](https://doi.org/10.48550/arXiv.2512.09524). arXiv:[2512.09524](https://arxiv.org/abs/2512.09524). Later; results on the Du-IN data under its own split. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neurosketch-a-practical-design-recipe-for-neural-decoding) [wiki: arxiv-2512.09524](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.09524/article.md)
11. <a id="ref-11"></a>Yuan, B. A., Makin, J. G. “Improving Speech Decoding from ECoG with Self-Supervised Pretraining.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2405.18639](https://doi.org/10.48550/arXiv.2405.18639). arXiv:[2405.18639](https://arxiv.org/abs/2405.18639). Concurrent; self-supervised ECoG pretraining. [concurrent] [wiki: arxiv-2405.18639](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.18639/article.md)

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
- [`components/M03/intracranial-speech-decoder-self-supervised-pretraining.csv`](../../components/M03/intracranial-speech-decoder-self-supervised-pretraining.csv): M03 topic "intracranial-speech-decoder-self-supervised-pretraining", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M05/neural-speech-channel-subset-selection.csv`](../../components/M05/neural-speech-channel-subset-selection.csv): M05 topic "neural-speech-channel-subset-selection", every candidate paper with its decision (7329 slot-filled, 37 pattern match, usual design in 7, 8 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

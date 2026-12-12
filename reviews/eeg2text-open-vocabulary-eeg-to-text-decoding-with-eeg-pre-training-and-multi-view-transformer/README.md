# EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer

Hanwen Liu, Daniel Hajialigol, Benny Antony, Aiguo Han, Xuan Wang. IEEE BigData 2024 (first public May 2024). DOI: [10.1109/BigData62323.2024.10825980](https://doi.org/10.1109/BigData62323.2024.10825980); arXiv: [2405.02165](https://arxiv.org/abs/2405.02165)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent reading; image viewing (pre-training) | Reading or listening |  | ● Standard (As ZuCo.) |
| M02 Teacher signal | Displayed sentence text | Stimulus text labels |  | ● Standard (As Wang and Ji.) |
| M03 Train / calibrate | Masked EEG pre-training | Supervised task only |  | ● Standard (DeWave prior; gains 0.009-0.045.) |
| M04 Use-time act | Silent reading | Reading or listening |  | ● Standard (Perception only.) |
| M05 Sensing | ZuCo 105-channel EEG | Research EEG |  | ● Standard (Normalization unstated.) |
| M06 Decoding | Ten regional encoders | One encoder, all channels |  | ● Standard (+0.007 BLEU-1.) |
| M07 Runtime aids | Pretrained BART, no external LM | Lexicon or n-gram LM |  | ● Standard (Checkpoint unstated.) |
| M08 Output | BART sub-word tokens | Open-vocabulary tokens |  | ● Standard (As Wang and Ji.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Displayed sentences | Stimulus text |  | ● Standard (ZuCo version unstated.) |
| M12 Evaluation | Mode, split unstated; no noise test | Output without reference tokens | 31 of 32 | ▼ Behind (Baselines teacher-forced.) |
| M13 Hardware & limits | Offline, public data | Offline |  | ● Standard (No latency reported.) |

</details>

## Verdict

The paper changed the encoder's training, with masked EEG pre-training (M03), and its processing, with ten regional encoders (M06) [[1]](#ref-1). Both are standard: its own baseline DeWave already pre-trained a raw-EEG encoder by self-reconstruction [[2]](#ref-2), regional encoders appear in none of the 32 prior language decoders (Appendix), and each gain is one row with no spread on an unstated ZuCo split (Tables 3, 5-7). Its evaluation (M12) is behind: no generation mode or noise-input control is stated, both baselines are reprinted teacher-forced results [[3]](#ref-3), [[2]](#ref-2), and the Table 8 output keeps the teacher-forced token pattern<!--calc-->. A [concurrent] rerun of the Wang and Ji model falls from 41.2% BLEU-1 with teacher forcing to 11.6% without it, and gives 11.8% when trained and tested on random input [[4]](#ref-4): more than seven times the paper's 3.9-point gain over DeWave<!--calc-->. The claimed margin of "up to 5%" does not show that more language is decoded from EEG.

## Against the field, component by component

### M03 Training: masked EEG pre-training

**Usual approach:** None of the 32 prior language decoders pre-trains its brain encoder self-supervised (no , Appendix); they train on the labelled task, as in [[5]](#ref-5). The closest prior is the paper's baseline: DeWave pre-trains its raw-EEG encoder by self-reconstruction on ZuCo, 20.51% BLEU-1 against 16.58% without [[2]](#ref-2), uncredited in Sec. 5.

**State of the art:** MEG-XL (2026) [later] pre-trains on 2.5-minute MEG contexts with masked tokens and matches supervised word decoding with 1 h instead of 50 h of labelled data (listening MEG, top-10 balanced accuracy) [[6]](#ref-6).

As Sec. 5 notes, MAEEG reconstructed raw EEG earlier; the new step is its use before BART. In the paper's fractions, masked-token prediction adds 0.009 BLEU-1 over no pre-training (0.409 against 0.400; Tables 4-5), re-masking 0.031 (0.431) and image EEG 0.014 more (0.445; Table 6)<!--calc-->. Without seeds these gaps are not separable from noise<!--calc-->. Standard.

### M06 Processing: region-grouped multi-view encoder

**Usual approach:** All 32 prior language decoders use one encoder over all channels (no for regional encoders, Appendix), as the baseline does [[3]](#ref-3).

**State of the art:** No ZuCo text decoder tests regional encoders against one encoder; the closest result is BrainStack (2026) [later]: regional plus global experts reach 41.87% against 35.50% for the global expert alone (24 silent words, 10 subjects, three seeds) [[7]](#ref-7).

The authors say such modelling "has been overlooked in previous work" (Sec. 3.4), true of the 32 language decoders only (Appendix). Multi-view beats single-view by 0.007 BLEU-1 with image EEG (0.452 against 0.445) and 0.011 without (0.442 against 0.431; Table 6)<!--calc-->. Frozen, the regional encoders give 0.404 (Table 7), below one pre-trained encoder (0.431; Table 6). No random grouping tests the functional mapping (Sec. 4.2). Standard.

### M12 Evaluation: generation mode and input controls

**Usual approach:** 31 of the 32 prior decoders produce test output without reference tokens (decoder-class screen, Appendix): Makin et al. feed back the predicted word [[5]](#ref-5); Krishna et al. use beam search [[8]](#ref-8), [[9]](#ref-9). The exception is the paper's baseline, whose authors reported "an unintentional bug in the original evaluation code" (p. 1) [[3]](#ref-3).

**State of the art:** SemKey (2026) [later] tests ZuCo free-running on a sentence-disjoint split with several seeds and recovers 2.71% of reference content words from EEG against 0.04% from noise [[10]](#ref-10).

The paper states no generation mode, split, seeds or test-set size (Secs. 3-4), and its Table 8 output ("'s a a great romantic movie, but it is it the disaster movie one.") keeps the skeleton of the teacher-forced rerun output for that sentence [[4]](#ref-4)<!--calc-->. Both baselines used ZuCo 1.0 and 2.0 [[3]](#ref-3), [[2]](#ref-2), while the paper describes ZuCo 1.0 only (12 subjects, 1,107 sentences; Sec. 4.1); its DeWave row (0.413) is a result DeWave itself labels teacher-forced (Sec. 5) [[2]](#ref-2). Behind on the best comparable work: three earlier autoregressive text decoders, all read, state free-running or beam-search output, and Makin et al. add a noise control [[5]](#ref-5), [[8]](#ref-8), [[9]](#ref-9); the paper does neither.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading; image viewing (pre-training) | Reading or listening | – | standard |
| M02 Training-only supervision | Displayed sentence text | Stimulus text labels | – | standard |
| M03 Training and adaptation | Masked EEG pre-training | Supervised task only | MEG-XL, 1 h vs 50 h labels, 2026 [[6]](#ref-6) | standard |
| M04 Use-time action | Silent reading | Reading or listening | – | standard |
| M05 Sensors | ZuCo 105-channel EEG | Research EEG | – | standard |
| M06 Processing and decoding | Ten regional encoders | One encoder, all channels | BrainStack 41.87% vs 35.50%, 2026 [[7]](#ref-7) | standard |
| M07 Lexicon and LM | Pretrained BART, no external LM | Lexicon or n-gram LM | – | standard |
| M08 Output | BART sub-word tokens | Open-vocabulary tokens | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Displayed sentences | Stimulus text | – | standard |
| M12 Evaluation | Mode, split unstated; no noise test | Output without reference tokens (confirmed 31) | Recall 2.71% (noise 0.04%), no TF, 2026 [[10]](#ref-10) | behind |
| M13 Device and cost | Offline, public data | Offline | – | standard |

## Where the claims outrun the evidence

- "Up to 5%" (Abstract): the baselines are reprinted (values equal the original reports)<!--calc-->, used ZuCo 2.0 data the paper does not describe, and are teacher-forced [[2]](#ref-2), [[4]](#ref-4).
- Table 3 sets the raw-EEG model against DeWave's eye-fixation row; DeWave's raw-wave score is 20.51% [[2]](#ref-2) against the paper's 0.400 without pre-training, so the protocols differ<!--calc-->. Its DeWave ROUGE-1 row swaps DeWave's recall and F<!--calc-->.
- Sec. 4.2's gains over DeWave (+1.8/+1.9/+1.8/+1.6 BLEU-1 to 4) match the row without image EEG (0.431; Tables 5-6), not Table 3's +Pre-training row (0.445)<!--calc-->.
- "Coherent, contextually relevant, and high-quality" text (Sec. 4.2) was not measured.
- Table 2's "optimal" settings come from 3 batch sizes and 17 learning rates (Sec. 4.1).

## What the field needs next

- M12: free-running outputs for EEG, shuffled-EEG and noise inputs over seeds on a sentence-disjoint ZuCo split, scored against chance [[10]](#ref-10).
- M03: pre-training gains across labelled-data amounts and seeds [[6]](#ref-6).
- M06: regional encoders against random groupings of equal size.

## Questions for the authors

- Were Tables 3-8 generated with teacher forcing?
- Which ZuCo versions, subjects and split were used?
- Which DeWave input and split does the Table 3 row reproduce?
- What do the models score on random EEG, and over seeds?

## Appendix: literature search

Window: prior = first public before 2023-11; [concurrent] 2023-11 to 2024-11 (target first public 2024-05, arXiv v1); [later] after 2024-11. All three topics use one population and one setting: brain-signal language decoders from any recording modality (scalp EEG, MEG, fMRI, fNIRS, ECoG, sEEG, intracortical) with multi-word output, whether the language was read, heard, produced, attempted or imagined; versions merged. Population: 863 records, 688 unique studies keyword match. Screened at the target's time: the 23 studies first public before 2021-06 in the published brain-text tables; 3 studies first public 2021-06 to 2022-06 (Wang and Ji 2021 [[3]](#ref-3), Moses et al. 2021, a dual-channel fMRI caption decoder 2021); and 88 records first public 2022-07 to 2023-11 or dated 2022-2023 without a month: included 6 (Defossez et al. 2022, Tang et al. 2022, Metzger et al. 2022, Willett et al. 2023, Metzger et al. 2023, an MEG semantic reconstruction decoder 2023), merged as versions 14, excluded 64 (no multi-word language decoder, isolated units, acoustic output, datasets, reviews or perspectives), [concurrent] 4. Prior population: 32 unique studies; unclassified 0. The target's Table 3 also names DeWave [[2]](#ref-2) (first public 2023-09), which states its own teacher-forced evaluation (DeWave Sec. 5); adding it gives 2 teacher-forced priors. Same-group priors: 0 (no earlier decoder by the target's authors in the population). Novelty boundary: language decoders only, because self-supervised EEG pre-training was public earlier outside them (BENDR 2021 and MAEEG 2022, both credited in the target's Sec. 5), so the M03 change is its use for text decoding. Read in full besides the target: [[3]](#ref-3), [[2]](#ref-2), [[5]](#ref-5), [[8]](#ref-8), [[9]](#ref-9), [[4]](#ref-4), [[10]](#ref-10), [[6]](#ref-6), [[7]](#ref-7).

- M03, brain-encoder-self-supervised-pretraining-for-text-decoding. Inclusion rule: the population above; design compared: self-supervised pre-training of the brain encoder before supervised text decoding (output-side pretrained language models and supervised cross-participant transfer do not count; a reconstruction loss trained jointly with the task loss, as in Krishna et al.'s 2020 constrained VAE, is not pre-training and does not count). Slot-filled: 1,526 unique studies. Prior designs (of 32): self-supervised pre-training 0 (keyword match, references removed); usual design: encoder trained only on the supervised task, 32 of 32 (no keyword match for the design). The target's Table 3 baseline DeWave [[2]](#ref-2) (2023-09) has the design: self-reconstruction pre-training of a raw-EEG encoder, 20.51% against 16.58% BLEU-1 without. All years: masked reconstruction 37, self-supervised pre-training 39, pre-training on other brain data 3 (keyword match over 688 unique studies), none first public before 2023-11. State of the art [[6]](#ref-6). Known-item recall 1.0.
- M06, brain-region-grouped-multi-view-encoder. Inclusion rule: the population above; design compared: separate encoders per scalp or cortical region fused afterwards, versus one encoder over all channels (channel selection, attention weights and per-modality encoders do not count). Slot-filled: 7,345 unique studies. Prior designs (of 32): region-grouped encoders 0 (keyword match, references removed); usual design: one encoder over all channels, 32 of 32 (no keyword match for the design). All years: 15 keyword matches over 688 unique studies, none first public before 2023-11. State of the art [[7]](#ref-7) (isolated silent words, the closest result on this step). Known-item recall 1.0.
- M12, brain-text-generation-test-controls. Inclusion rule: the population above; design compared: how test outputs are produced and controlled. Slot-filled: 6,960 unique studies. Prior (of 32): test output without reference tokens 31 (screened by decoder class; 3 autoregressive text decoders read), teacher-forced test output 1 [[3]](#ref-3), noise-input control 1 (read [[5]](#ref-5)), null-model or permutation control 7 (keyword match), test on sentences absent from training stated 4 (2 read, 2 keyword match). Usual design: output without reference tokens, 31 of 32. Behind: 3 comparable autoregressive text decoders, all read, meet the condition [[5]](#ref-5), [[8]](#ref-8), [[9]](#ref-9); best comparable work [[5]](#ref-5). State of the art [[10]](#ref-10). Known-item recall 0.70 (7 of 10; the 3 missed, a surface-EMG phonetic-feature study in two versions and a visual-stimulation BCI, have no multi-word brain decoder and fall outside the population); the published table's own seed set gives 0.89.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, H., Hajialigol, D., Antony, B., Han, A., Wang, X. “EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer.” *2024 IEEE International Conference on Big Data (BigData)*, 2024, 1824-1833. doi:[10.1109/BigData62323.2024.10825980](https://doi.org/10.1109/BigData62323.2024.10825980). arXiv:[2405.02165](https://arxiv.org/abs/2405.02165). Target. Published as "EEG2Text: Open Vocabulary EEG-to-Text Translation with Multi-View Transformer". [wiki: arxiv-2405.02165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.02165/article.md)
2. <a id="ref-2"></a>Duan, Y., Zhou, J., Wang, Z., Wang, Y., Lin, C. “DeWave: Discrete EEG Waves Encoding for Brain Dynamics to Text Translation.” *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, 2023. arXiv:[2309.14030](https://arxiv.org/abs/2309.14030). Prior; the target's second baseline; self-supervised raw-EEG encoder, teacher-forced evaluation.
3. <a id="ref-3"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior; the target's main baseline. arXiv v3 adds the authors' note on an evaluation-code bug. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
4. <a id="ref-4"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2026, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Concurrent; rerun of the Wang and Ji model with and without teacher forcing and with random inputs. [concurrent] [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md)
5. <a id="ref-5"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). Prior; free-running encoder-decoder with a noise-input control. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md) [wiki: pmc-10560395-makin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560395-makin/article.md)
6. <a id="ref-6"></a>Jayalath, D., Parker Jones, O. “MEG-XL: Data-Efficient Brain-to-Text via Long-Context Pre-Training.” *arXiv preprint*, 2026. arXiv:[2602.02494](https://arxiv.org/abs/2602.02494). Later; masked-token MEG pre-training for word decoding across labelled-data amounts. [later] [wiki: arxiv-2602.02494](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.02494/article.md)
7. <a id="ref-7"></a>Zhao, Z., Zhou, J., Jiang, X., Cao, B., Ma, W., Shen, Y., et al. “BrainStack: Neuro-MoE with Functionally Guided Expert Routing for EEG-Based Language Decoding.” *arXiv preprint*, 2026. arXiv:[2601.21148](https://arxiv.org/abs/2601.21148). Later; regional experts against a single global encoder, silent-word EEG. [later] [wiki: arxiv-2601.21148](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.21148/article.md)
8. <a id="ref-8"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). Prior; EEG character CTC and attention models, beam search at inference. [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
9. <a id="ref-9"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “EEG based Continuous Speech Recognition using Transformers.” *arXiv preprint*, 2020. arXiv:[2001.00501](https://arxiv.org/abs/2001.00501). Prior; EEG Transformer encoder-decoder with beam search and an external 4-gram LM. [wiki: arxiv-2001.00501-eegtransformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00501-eegtransformer/article.md)
10. <a id="ref-10"></a>Wang, Y., Wang, H., Guo, Y., Yang, H., Li, X. “Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding.” *arXiv preprint*, 2026. arXiv:[2603.03312](https://arxiv.org/abs/2603.03312). Later; ZuCo without teacher forcing, sentence-disjoint split, noise-input test; lists the target under teacher-forced results. [later] [wiki: arxiv-2603.03312](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03312/article.md)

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
- [`components/M03/brain-encoder-self-supervised-pretraining-for-text-decoding.csv`](../../components/M03/brain-encoder-self-supervised-pretraining-for-text-decoding.csv): M03 topic "brain-encoder-self-supervised-pretraining-for-text-decoding", every candidate paper with its decision (1526 slot-filled, 688 pattern match, usual design in 32, 3 read in full)
- [`components/M06/brain-region-grouped-multi-view-encoder.csv`](../../components/M06/brain-region-grouped-multi-view-encoder.csv): M06 topic "brain-region-grouped-multi-view-encoder", every candidate paper with its decision (7345 slot-filled, 688 pattern match, usual design in 32, 2 read in full)
- [`components/M12/brain-text-generation-test-controls.csv`](../../components/M12/brain-text-generation-test-controls.csv): M12 topic "brain-text-generation-test-controls", every candidate paper with its decision (6960 slot-filled, 688 pattern match, usual design in 23, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

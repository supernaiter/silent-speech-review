# EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer

Hanwen Liu, Daniel Hajialigol, Benny Antony, Aiguo Han, Xuan Wang. IEEE BigData 2024 (first public May 2024). DOI: [10.1109/BigData62323.2024.10825980](https://doi.org/10.1109/BigData62323.2024.10825980); arXiv: [2405.02165](https://arxiv.org/abs/2405.02165)

## Verdict

The paper changed the encoder's training, with masked EEG pre-training (M03), and its processing, with ten regional encoders (M06) [[1]](#ref-1). Neither design appears among the 32 prior brain-signal language decoders (Appendix), but both are standard: each gain is one row, no spread reported, on an unstated ZuCo split (Tables 3, 5-7). Its evaluation (M12) is behind: the paper does not say whether text was generated with teacher forcing, reports no noise-input control, and compares against two reprinted, teacher-forced baselines [[2]](#ref-2), [[3]](#ref-3). A [concurrent] rerun of the Wang and Ji model falls from 41.2 BLEU-1 with teacher forcing to 11.6 without it and 11.8 on random input [[4]](#ref-4), a gap more than seven times the paper's 3.9-point BLEU-1 gain over DeWave (inference). Later work lists the paper's 45.2 BLEU-1 among teacher-forced results [[5]](#ref-5); the claimed margin of "up to 5%" does not show that more language is decoded from EEG.

## Against the field, component by component

### M03 Training: masked EEG pre-training

**Usual approach:** None of the 32 prior decoders pre-trains its brain encoder with a self-supervised objective (keyword match, Appendix); the encoder learns from the labelled task only, as in [[6]](#ref-6) and the paper's baseline [[2]](#ref-2).

**State of the art:** MEG-XL (2026) [later] pre-trains on 2.5-minute MEG contexts with masked tokens and matches supervised word decoding with 1 h instead of 50 h of labelled data (listening MEG, top-10 balanced accuracy over a fixed vocabulary); with abundant recordings, training from scratch eventually wins [[7]](#ref-7).

The authors credit BrainBERT, BENDR and MAEEG, which "greatly inspired" the design (Sec. 5). Masked-token prediction adds 0.009 BLEU-1 over no pre-training (0.409 against 0.400; Tables 4-5), re-masking 0.031 (0.431, +8% relative) and image EEG 0.014 more (0.445; Table 6) (inference). Without seeds or a stated split, such gaps are not separable from run-to-run variation (inference); MEG-XL measures the benefit across labelled-data amounts, which this paper fixes. Standard.

### M06 Processing: region-grouped multi-view encoder

**Usual approach:** All 32 prior decoders encode the channels with one network (keyword match, Appendix), as the baseline does with word-level band features [[2]](#ref-2).

**State of the art:** On ZuCo without teacher forcing, SemKey (2026) [later] reaches 29.56% 10-way sentence retrieval (chance 10%) on a sentence-disjoint split [[5]](#ref-5); the paper reports no chance reference to compare.

The authors say such spatial modelling "has been overlooked in previous work" (Sec. 3.4), and the Appendix agrees for language decoders. The effect is small: multi-view beats single-view by 0.007 BLEU-1 with image EEG (0.452 against 0.445, +1.6%; Table 6) (inference). With regional encoders frozen it gives 0.404 (Table 7), level with the plain convolutional transformer (0.400; Table 3). No random grouping tests the functional mapping (Sec. 4.2). Standard.

### M12 Evaluation: generation mode and input controls

**Usual approach:** 31 of the 32 prior decoders produce test output without reference tokens (decoder-class screen, Appendix): Makin et al. feed back the predicted word [[6]](#ref-6); Krishna et al. decode by beam search [[8]](#ref-8), [[9]](#ref-9). The exception is the paper's baseline, whose authors reported "an unintentional bug in the original evaluation code" (p. 1) [[2]](#ref-2).

**State of the art:** SemKey (2026) [later] tests ZuCo free-running on a sentence-disjoint split with several seeds and recovers 2.71% of reference content words from EEG against 0.04% from noise [[5]](#ref-5).

The paper states no generation mode, split, seeds or test-set size (Secs. 3-4, Tables 3-7). Its Wang and Ji row (40.1 BLEU-1) is their model trained on ZuCo 1.0 plus ZuCo 2.0 normal reading [[2]](#ref-2), while the paper describes only ZuCo 1.0 (12 subjects, 1,107 sentences; Sec. 4.1); its DeWave row (41.35) sits in the teacher-forced block of later comparisons [[5]](#ref-5). Behind on the best comparable work: three earlier autoregressive text decoders, all read, state free-running or beam-search test output, and Makin et al. add a noise control [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading; image viewing (pre-training) | Reading or listening | – | standard |
| M02 Training-only supervision | Displayed sentence text | Stimulus text labels | – | standard |
| M03 Training and adaptation | Masked EEG pre-training | Supervised task only | MEG-XL, 1 h vs 50 h labels, 2026 [[7]](#ref-7) | standard |
| M04 Use-time action | Silent reading | Reading or listening | – | standard |
| M05 Sensors | ZuCo 105-channel EEG | Research EEG | – | standard |
| M06 Processing and decoding | Ten regional encoders | One encoder, all channels | 29.56% 10-way, no TF, 2026 [[5]](#ref-5) | standard |
| M07 Lexicon and LM | Pretrained BART, no external LM | Lexicon or n-gram LM | – | standard |
| M08 Output | BART sub-word tokens | Open-vocabulary tokens | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Displayed sentences | Stimulus text | – | standard |
| M12 Evaluation | Mode, split unstated; no noise test | Output without reference tokens (confirmed 31) | Recall 2.71% (noise 0.04%), no TF, 2026 [[5]](#ref-5) | behind |
| M13 Device and cost | Offline, public data | Offline | – | standard |

## Where the claims outrun the evidence

- "Up to 5%" over the state of the art (Abstract): the baselines are reprinted, not rerun (Sec. 4.1), one used ZuCo data the paper does not describe, and both are teacher-forced [[4]](#ref-4).
- Sec. 4.2's pre-training gains over DeWave (+1.8/+1.9/+1.8/+1.6 BLEU-1 to 4) match the row without image EEG (0.431; Tables 5-6), not Table 3's +Pre-training row (0.445), 3.2 points above DeWave (inference).
- "Coherent, contextually relevant, and high-quality" text (Sec. 4.2) was not measured; in the rerun, teacher-forced output for one sentence is identical for EEG and random input [[4]](#ref-4).
- Table 2's "optimal" settings come from 3 batch sizes and 17 learning rates (Sec. 4.1) with no validation set named.
- Zero-shot image-to-text rests on two examples (Appendix B); inner-speech transfer is asserted, not tested (Sec. 3.2).

## What the field needs next

- M12: free-running outputs for EEG, shuffled-EEG and noise inputs over several seeds on a sentence-disjoint ZuCo split, scored by retrieval against chance [[5]](#ref-5).
- M03: pre-training gains across labelled-data amounts and seeds [[7]](#ref-7).
- M06: regional encoders against random groupings of equal size.

## Questions for the authors

- Were Tables 3-7 generated with teacher forcing, and what do the models score free-running?
- Which ZuCo versions, tasks and subjects were used, and were test sentences excluded from training?
- What do the models score on random or shuffled EEG?
- Which data selected the Table 2 settings, and what is the spread over seeds?

## Appendix: literature search

Window: prior = first public before 2023-11; [concurrent] 2023-11 to 2024-11 (target first public 2024-05, arXiv v1); [later] after 2024-11. All three topics use one population and one setting: brain-signal language decoders from any recording modality (scalp EEG, MEG, fMRI, fNIRS, ECoG, sEEG, intracortical) with multi-word output, whether the language was read, heard, produced, attempted or imagined; versions merged. Population: 863 records, 688 unique studies keyword match. Screened at the target's time: the 23 studies first public before 2021-06 in the published brain-text tables; 3 studies first public 2021-06 to 2022-06 (Wang and Ji 2021 [[2]](#ref-2), Moses et al. 2021, a dual-channel fMRI caption decoder 2021); and 88 records first public 2022-07 to 2023-11 or dated 2022-2023 without a month: included 6 (Defossez et al. 2022, Tang et al. 2022, Metzger et al. 2022, Willett et al. 2023, Metzger et al. 2023, an MEG semantic reconstruction decoder 2023), merged as versions 14, excluded 64 (no multi-word language decoder, isolated units, acoustic output, datasets, reviews or perspectives), [concurrent] 4. Prior population: 32 unique studies; unclassified 0. The target's Table 3 also names DeWave [[3]](#ref-3) (first public 2023-09), which later comparisons list among teacher-forced results [[5]](#ref-5); adding it gives 2 teacher-forced priors (inference). Read in full besides the target: [[2]](#ref-2), [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9), [[4]](#ref-4), [[5]](#ref-5), [[7]](#ref-7).

- M03, brain-encoder-self-supervised-pretraining-for-text-decoding. Inclusion rule: the population above; design compared: self-supervised pre-training of the brain encoder before supervised text decoding (output-side pretrained language models and supervised cross-participant transfer do not count). Slot-filled: 1,526 unique studies. Prior designs (of 32): self-supervised pre-training 0 (keyword match, references removed); usual design: encoder trained only on the supervised task, 32 of 32 (keyword match). All years: masked reconstruction 37, self-supervised pre-training 39, pre-training on other brain data 3 (keyword match over 688 unique studies), none first public before 2023-11. State of the art [[7]](#ref-7). Known-item recall 1.0.
- M06, brain-region-grouped-multi-view-encoder. Inclusion rule: the population above; design compared: separate encoders per scalp or cortical region fused afterwards, versus one encoder over all channels (channel selection, attention weights and per-modality encoders do not count). Slot-filled: 7,345 unique studies. Prior designs (of 32): region-grouped encoders 0 (keyword match, references removed); usual design: one encoder over all channels, 32 of 32 (keyword match). All years: 15 keyword matches over 688 unique studies, none first public before 2023-11. State of the art [[5]](#ref-5). Known-item recall 1.0.
- M12, brain-text-generation-test-controls. Inclusion rule: the population above; design compared: how test outputs are produced and controlled. Slot-filled: 6,960 unique studies. Prior (of 32): test output without reference tokens 31 (screened by decoder class; 3 autoregressive text decoders read), teacher-forced test output 1 [[2]](#ref-2), noise-input control 1 (read [[6]](#ref-6)), null-model or permutation control 7 (keyword match), test on sentences absent from training stated 4 (2 read, 2 keyword match). Usual design: output without reference tokens, 31 of 32. Behind: 3 comparable autoregressive text decoders, all read, meet the condition [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9); best comparable work [[6]](#ref-6). State of the art [[5]](#ref-5). Known-item recall 0.89.

## References

Numbered by first citation. BibTeX in the same order and keys: [eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer.bib](eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer.bib).

1. <a id="ref-1"></a>Liu, H., Hajialigol, D., Antony, B., Han, A., Wang, X. “EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer.” *2024 IEEE International Conference on Big Data (BigData)*, 2024, 1824-1833. doi:[10.1109/BigData62323.2024.10825980](https://doi.org/10.1109/BigData62323.2024.10825980). arXiv:[2405.02165](https://arxiv.org/abs/2405.02165). Target. Published as "EEG2Text: Open Vocabulary EEG-to-Text Translation with Multi-View Transformer". [wiki: arxiv-2405.02165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.02165/article.md)
2. <a id="ref-2"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior; the target's main baseline. arXiv v3 adds the authors' note on an evaluation-code bug. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
3. <a id="ref-3"></a>Duan, Y., Zhou, J., Wang, Z., Wang, Y., Lin, C. “DeWave: Discrete EEG Waves Encoding for Brain Dynamics to Text Translation.” *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, 2023. arXiv:[2309.14030](https://arxiv.org/abs/2309.14030). Prior; the target's second baseline, cited in Table 3.
4. <a id="ref-4"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2026, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Concurrent; rerun of the Wang and Ji model with and without teacher forcing and with random inputs. [concurrent] [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md)
5. <a id="ref-5"></a>Wang, Y., Wang, H., Guo, Y., Yang, H., Li, X. “Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding.” *arXiv preprint*, 2026. arXiv:[2603.03312](https://arxiv.org/abs/2603.03312). Later; ZuCo without teacher forcing, sentence-disjoint split, noise-input test; lists the target under teacher-forced results. [later] [wiki: arxiv-2603.03312](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03312/article.md)
6. <a id="ref-6"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). Prior; free-running encoder-decoder with a noise-input control. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md) [wiki: pmc-10560395-makin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560395-makin/article.md)
7. <a id="ref-7"></a>Jayalath, D., Parker Jones, O. “MEG-XL: Data-Efficient Brain-to-Text via Long-Context Pre-Training.” *arXiv preprint*, 2026. arXiv:[2602.02494](https://arxiv.org/abs/2602.02494). Later; masked-token MEG pre-training for word decoding across labelled-data amounts. [later] [wiki: arxiv-2602.02494](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.02494/article.md)
8. <a id="ref-8"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). Prior; EEG character CTC and attention models, beam search at inference. [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
9. <a id="ref-9"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “EEG based Continuous Speech Recognition using Transformers.” *arXiv preprint*, 2020. arXiv:[2001.00501](https://arxiv.org/abs/2001.00501). Prior; EEG Transformer encoder-decoder with beam search and an external 4-gram LM. [wiki: arxiv-2001.00501-eegtransformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00501-eegtransformer/article.md)

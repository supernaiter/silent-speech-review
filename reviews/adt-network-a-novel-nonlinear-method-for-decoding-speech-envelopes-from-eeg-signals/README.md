# ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals

Liu R, Liu C, Cui D, et al. Trends in Hearing 28, 2024. [doi:10.1177/23312165241282872](https://doi.org/10.1177/23312165241282872)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening to narrated stories | Listening |  | ● Standard (Public corpora.) |
| M02 Teacher signal | Stimulus envelope (gammatone, power 0.6) | Speech envelope |  | ● Standard (Negative Pearson loss.) |
| M03 Train / calibrate | One model over subjects, no subject input | Subject-independent model |  | ● Standard (HappyQuokka's subject conditioner removed; within-subject test.) |
| M04 Use-time act | Listening only | Listening |  | ● Standard (Perception.) |
| M05 Sensing | 64-channel scalp EEG, 85 + 18 subjects | 64-channel scalp EEG |  | ● Standard (SparrKULee and DTU.) |
| M06 Decoding | EEGNet-style front end plus anticausally masked transformer | Convolutional or fully connected, of 9 earlier networks | 6 of 9 | ● Standard (Post-stimulus restriction as in linear decoders; not enforced in code.) |
| M07 Runtime aids | None | None |  | – Not applicable (No lexicon.) |
| M08 Output | Speech envelope | Envelope |  | ● Standard (Continuous output.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Stimulus envelope | Stimulus envelope |  | ● Standard (Pearson r per subject.) |
| M12 Evaluation | Held-out segments plus unseen DTU listeners; one run per model | Unseen-subject test |  | ● Standard (DTU test as in VLAAI; no seeds.) |
| M13 Hardware & limits | Offline, GPU | Laboratory |  | – Not applicable (Offline study.) |

</details>

## Verdict

At publication (October 2024) ADT's mean Pearson r of 0.168 on held-out segments of SparrKULee training subjects, a within-subject test, was below the best earlier system as its authors designed it: HappyQuokka, which credits its within-subject score of 0.1895 on the official challenge test to a subject conditioner [[1]](#ref-1), is reported at 0.185 on an 80/10/10 split of the same corpus [[2]](#ref-2) ([concurrent]), and ADT beats it only with that conditioner removed (0.168 vs 0.159) [[3]](#ref-3). Today the best value on such a split is 0.211 with subject identity [[4]](#ref-4) and 0.170 without [[5]](#ref-5) (both [later]). The changed component, the decoder (M06), is standard: restricting reconstruction to EEG at and after each stimulus sample is the convention of linear backward decoders, which ADT moves into transformer attention; the gain it measures is real against its own unmasked and causal variants (0.168 vs 0.161 and 0.146), but the released model does not enforce the restriction it describes. The band conclusions rest on zeroing kernels without retraining.

## Against the field, component by component

### M06 Decoding: anticausally masked transformer

**Usual approach:** Of 9 earlier networks that regress a continuous speech representation from listening EEG, 6 are convolutional or fully connected networks on an EEG window and 2 are transformers (Appendix). VLAAI's receptive field spans (−1.94, 2.19) s, past and future EEG [[6]](#ref-6); Ciccarelli's network reads a fixed 26-sample (about 250 ms) segment, the length of its linear kernel [[7]](#ref-7). Linear backward decoders, 27 of 33 envelope decoders before 2022-03 in the same topic table (Appendix), reconstruct the envelope over a "post-stimulus integration-window length" [[8]](#ref-8), 250 ms in VLAAI's baseline [[6]](#ref-6); this review counts that convention as the precedent for an anticausal window. ADT imposes the direction through an attention mask; its DTU test repeats VLAAI's second test set [[6]](#ref-6).

**State of the art:** 0.211 mean Pearson r on an 80/10/10 split of SparrKULee with subject-identity modulation [[4]](#ref-4) ([later], 2026), 0.043 above ADT<!--calc-->; without subject input the best is 0.170 [[5]](#ref-5) ([later]), level with ADT.

The mask ablation is the strongest evidence, since both sides share data, labels, architecture and training: on SparrKULee 0.168 with the anticausal mask, 0.161 without, 0.146 with a causal mask [[3]](#ref-3). On DTU the unmasked model is not significantly worse (0.154 vs 0.167, p > .05), while the causal mask still costs 0.049<!--calc-->. So attending to later EEG matters; that excluding earlier EEG helps is shown on one corpus only, by 4.3%<!--calc-->.

The released code does not implement the described restriction. Its mask keeps only strictly later keys (models/adt_env.py:61), while the residual path keeps the current sample, and the paper's equation, Mask(i,j) = 0 for i ≥ j, is the causal pattern. The 16-sample temporal convolution and the two kernel-3 feed-forward convolutions per block use 'same' padding (lines 8, 66): the front end reaches 7 earlier samples and the four blocks add 8 more, about 15 samples or 234 ms of earlier EEG at 64 Hz<!--calc-->. A [later] attention classifier enforces the direction strictly, with anticausal convolutions on its EEG branch [[9]](#ref-9). Verdict: standard: a known convention carried into a new block, with a result below HappyQuokka as designed.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to narrated stories | Listening | – | standard |
| M02 Training-only supervision | Stimulus envelope (gammatone, power 0.6) | Speech envelope | – | standard |
| M03 Training and adaptation | One model over subjects, no subject input | Subject-independent model | – | standard |
| M04 Use-time action | Listening only | Listening | – | standard |
| M05 Sensors | 64-channel scalp EEG, 85 + 18 subjects | 64-channel scalp EEG | – | standard |
| M06 Processing and decoding | EEGNet-style front end plus anticausally masked transformer | Convolutional or fully connected, of 9 earlier networks (6) | 0.211 r SparrKULee 80/10/10 with subject identity, 2026 [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Speech envelope | Envelope | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus envelope | Stimulus envelope | – | standard |
| M12 Evaluation | Held-out segments plus unseen DTU listeners; one run per model | Unseen-subject test | – | standard |
| M13 Device and cost | Offline, GPU | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- The lead over HappyQuokka. The authors removed HappyQuokka's "feature injections related to identity" (Methods), the component its own authors credit for their within-subject result, "likely thanks to our use of the auxiliary global conditioner" [[1]](#ref-1); the 0.009 margin<!--calc--> over that weakened baseline comes from one network per model, with no seeds (Results, Experiment 2), and is not significant on DTU (Fig. 6). Published VLAAI values on 80/10/10 splits of this corpus range from 0.130 here to 0.153 [[5]](#ref-5) and 0.161 [[2]](#ref-2); these differ in lab, split and window, so they are not run spread, but the margin is smaller<!--calc-->.
- The frequency-band reading. Kernels are zeroed in the trained network without retraining (Experiment 3). Removing any single kernel lowers r from 0.168 to between 0.0818 and 0.1078 (Table 1), a 36% to 51% drop<!--calc-->. The high-band pair (0.0683) and the low-band triple (0.0696) differ by 0.0013 against subject SDs near 0.034, and no test is reported<!--calc-->. "Low- and high-frequency EEG are more critical" (Abstract) therefore rests on the mid-band group (0.0842) alone.
- Interpretability as an advantage. Reading a convolutional decoder through its first-layer weights is what Ciccarelli et al. did in 2019 [[7]](#ref-7). The authors concede that the spatial readings "remain somewhat subjective" (Discussion). Prefrontal, eye-like kernels (Fig. 7) are read as noise removal; ocular activity tracking the story is the untested alternative.

## What the field needs next

- M06: ADT with strict anticausality (zero-padded convolutions and a mask that keeps the current sample) against a symmetric window of equal span, over at least three seeds.
- M12: the official ICASSP 2023 regression test sets, held-out stories and held-out subjects, with HappyQuokka retrained with its subject conditioner.
- M06: band importance by retraining on band-stopped EEG.

## Questions for the authors

- Which mask produced the reported scores: the equation's (keys j ≤ i) or the released code's (keys j > i only)?
- Were the embedding size and the block count chosen on validation or test segments?
- How many training runs lie behind each value in Figs. 5 and 6, and what is their spread?

## Appendix: literature search

- M06 eeg-speech-envelope-decoder-architecture Inclusion rule: neural networks that regress the speech envelope or another continuous speech representation (mel spectrogram, waveform) from scalp EEG recorded during listening; linear backward decoders, CCA and mutual-information decoders, match/mismatch and attention classifiers, encoding models, imagined or produced speech, MEG, fMRI, intracranial recordings, reviews and neurophysiology studies excluded; versions merged. Prior = before 2024-04; [concurrent] 2024-04 to 2025-04; [later] after (target first public 2024-10). Keyword matches: 165 unique studies (7345 slot-filled), all 279 candidates decided: 15 included, 254 excluded, 7 merged versions, 3 entries of the target. Prior studies: 9, of which 4 are in the collection (Ciccarelli 2019, Zhang 2020, an infant CNN study 2021, VLAAI 2022) and 5 have designs from their descriptions (de Taillez 2017, Thornton 2022, Xu 2022a, Xu/Zhang 2022b, HappyQuokka 2023). [concurrent]: 5 (FESDE, a cross-attention WaveNet, a contrastive transformer, SDN-Net, SSM2Mel); [later]: 6. Designs of the 9 prior studies: convolutional or fully connected 6, transformer 2, recurrent 1; EEG span crossing the stimulus sample both ways 1 (VLAAI), one fixed 250 ms segment 1 (Ciccarelli), span not classified 7. Of the target's own references, Krishna 2020 (EEG while speaking), two music studies, stereotactic and ECoG studies, a classifier, linear, CCA and mutual-information methods and toolboxes are excluded; Zhou 2022 (spectrogram from EEG) is excluded from the count: the citation does not state a listening task. Linear backward decoders or CCA: 27 of 33 envelope decoders before 2022-03 in the same table, the period for which the table labels linear designs. Read in full: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5), [[2]](#ref-2), [[4]](#ref-4), [[9]](#ref-9). Values compared for the standing: HappyQuokka with its conditioner 0.185, SSM2Mel 0.208 and HFFN-ID 0.211 on 80/10/10 SparrKULee splits with subject identity; DECAF 0.170 without. Known-item recall 1.0 (2 of 2).
- Code consulted for conditions the text omits: github.com/ruix6/ADT_Network, commit e31ad25.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Piao, Z., Kim, M., Yoon, H., Kang, H. “HappyQuokka System for ICASSP 2023 Auditory EEG Challenge.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-2. doi:[10.1109/ICASSP49357.2023.10095477](https://doi.org/10.1109/ICASSP49357.2023.10095477). arXiv:[2305.06806](https://arxiv.org/abs/2305.06806). Prior; cited by the target and retrained by it as a baseline; winner of the 2023 challenge regression task.
2. <a id="ref-2"></a>Fan, C., Zhang, S., Zhang, J., Pan, Z., Lv, Z. “SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG.” *arXiv preprint*, 2025. arXiv:[2501.10402](https://arxiv.org/abs/2501.10402). Concurrent; reports HappyQuokka and VLAAI on an 80/10/10 split of SparrKULee. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ssm2mel-state-space-model-to-reconstruct-mel-spectrogram-from-the-eeg) [wiki: arxiv-2501.10402](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.10402/article.md) [wiki: arxiv-2501-10402-ssm2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501-10402-ssm2mel/article.md)
3. <a id="ref-3"></a>Liu, R., Liu, C., Cui, D., Zhang, H., Xu, X., Duan, Y., et al. “ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals.” *Trends in Hearing*, 2024, 28, 23312165241282872. doi:[10.1177/23312165241282872](https://doi.org/10.1177/23312165241282872). Target. Published online 2024-10-14 (PMC11489951). [concurrent] [wiki: doi-10.1177-23312165241282872](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1177-23312165241282872/article.md) [wiki: pmc-11489951-adt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11489951-adt/article.md) [wiki: pmc-11489951-adt-envelope](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11489951-adt-envelope/article.md)
4. <a id="ref-4"></a>Huang, C., Liu, Z., Peng, Y., Kong, W. “HFFN-ID: A Hierarchical Feature Fusion Network with Bi-Phase Subject ID Modulation for EEG Mel-Spectrogram Reconstruction.” *Proceedings of the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI 2026)*, 2026. doi:[10.24963/ijcai.2026/402](https://doi.org/10.24963/ijcai.2026/402). Later; best envelope value on an 80/10/10 SparrKULee split, with subject identity. [later] [wiki: ijcai-2026-402-hffnid](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ijcai-2026-402-hffnid/article.md)
5. <a id="ref-5"></a>Thakkar, K., Elhilali, M. “DECAF: Dynamic Envelope Context-Aware Fusion for Speech-Envelope Reconstruction from EEG.” *ICASSP 2026 - 2026 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026, 1-5. doi:[10.1109/ICASSP55912.2026.11461383](https://doi.org/10.1109/ICASSP55912.2026.11461383). arXiv:[2602.19395](https://arxiv.org/abs/2602.19395). Later; retrains HappyQuokka and VLAAI on SparrKULee. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decaf-dynamic-envelope-context-aware-fusion-for-speech-envelope-reconstruction-from-eeg) [wiki: arxiv-2602.19395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19395/article.md)
6. <a id="ref-6"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13(1), 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Prior; cited by the target and used as its baseline; first public as bioRxiv preprint 10.1101/2022.09.28.509945. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)
7. <a id="ref-7"></a>Ciccarelli, G., Nolan, M., Perricone, J., Calamia, P. T., Haro, S., O'Sullivan, J., et al. “Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods.” *Scientific Reports*, 2019, 9(1), 11538. doi:[10.1038/s41598-019-47795-0](https://doi.org/10.1038/s41598-019-47795-0). Prior; cited by the target. [wiki: doi-10.1038-s41598-019-47795-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-019-47795-0/article.md)
8. <a id="ref-8"></a>Vanthornhout, J., Decruy, L., Wouters, J., Simon, J. Z., Francart, T. “Speech Intelligibility Predicted from Neural Entrainment of the Speech Envelope.” *Journal of the Association for Research in Otolaryngology*, 2018, 19(2), 181-191. doi:[10.1007/s10162-018-0654-z](https://doi.org/10.1007/s10162-018-0654-z). Prior; linear backward decoder with a post-stimulus integration window. [wiki: pmc-5878153-entrainment](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5878153-entrainment/article.md)
9. <a id="ref-9"></a>Garcia-Ugarte, I., Eguinoa, R., San Martin, R., Paternain, D., Vidaurre, C. “CA-TCN: A Causal-Anticausal Temporal Convolutional Network for Direct Auditory Attention Decoding.” *arXiv preprint*, 2026. arXiv:[2603.26394](https://arxiv.org/abs/2603.26394). Later; attention classifier, outside the regression population; design comparison only. [later] [wiki: arxiv-2603.26394-catcn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.26394-catcn/article.md)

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
- [`components/M06/eeg-speech-envelope-decoder-architecture.csv`](../../components/M06/eeg-speech-envelope-decoder-architecture.csv): M06 topic "eeg-speech-envelope-decoder-architecture", every candidate paper with its decision (7345 slot-filled, 165 pattern match, usual design in 27, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [An Accurate and Rapidly Calibrating Speech Neuroprosthesis](../an-accurate-and-rapidly-calibrating-speech-neuroprosthesis/) (2024). Lowest online large-vocabulary error of any speech neuroprosthesis, then and now: 2.5% WER, with 248 h of home use, in one participant. Rapid calibration is a cross-study claim.
- [Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models](../brain-to-text-decoding-with-context-aware-neural-representations-and-large-language-models/) (2024). Best Brain-to-Text '24 result when posted (5.77% word error vs 8.93%), now passed (5.01%). Diphone outputs help; most of the lead comes from an LLM merging ten decoders, an earlier idea.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

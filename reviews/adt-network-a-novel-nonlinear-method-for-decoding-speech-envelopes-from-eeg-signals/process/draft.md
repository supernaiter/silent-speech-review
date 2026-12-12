# ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals

Liu R, Liu C, Cui D, et al. Trends in Hearing 28, 2024. [doi:10.1177/23312165241282872](https://doi.org/10.1177/23312165241282872)

## Verdict

At publication (October 2024) ADT's mean Pearson r of 0.168 on held-out speech of SparrKULee training subjects was level with the best earlier system, HappyQuokka, which scored 0.159 when the authors retrained it in their pipeline [[1]](#ref-1) and 0.1895 on the official within-subject challenge test, a different split [[2]](#ref-2); today the best value under ADT's condition is 0.170 [[3]](#ref-3), a tie. The changed component, the decoder (M06), is standard: restricting reconstruction to EEG at and after each stimulus sample is the convention of linear backward decoders, which ADT moves into transformer attention; the gain it measures is real against its own unmasked and causal variants (0.168 vs 0.161 and 0.146), but the released model does not enforce the restriction it describes. The lead over HappyQuokka (0.009 on SparrKULee<!--calc-->, not significant on unseen DTU listeners) comes from one trained network per model and a HappyQuokka stripped of its subject-identity input. The frequency-band conclusions rest on zeroing kernels in a trained network, which measures fragility, not band importance.

## Against the field, component by component

### M06 Decoding: anticausally masked transformer

**Usual approach:** Of 9 earlier networks that regress a continuous speech representation from listening EEG, 6 are convolutional or fully connected networks on an EEG window and 2 are transformers (Appendix). VLAAI's receptive field spans (−1.94, 2.19) s, past and future EEG [[4]](#ref-4); Ciccarelli's network reads the same 26-sample (about 250 ms) segment as its linear kernel [[5]](#ref-5). Linear backward decoders, 27 of 33 envelope decoders before 2022-03 in the same topic table (Appendix), filter EEG over a "post-stimulus integration window" [[6]](#ref-6), 250 ms in VLAAI's baseline [[4]](#ref-4). ADT imposes that direction through an attention mask; its DTU test repeats VLAAI's second test set [[4]](#ref-4).

**State of the art:** 0.170 mean Pearson r on held-out stories of SparrKULee training subjects, HappyQuokka retrained at 0.162 [[3]](#ref-3) ([later], 2026); ADT's 0.168 is level with it.

The mask ablation is the strongest evidence, since both sides share data, labels, architecture and training: on SparrKULee 0.168 with the anticausal mask, 0.161 without, 0.146 with a causal mask [[1]](#ref-1). On DTU the unmasked model is not significantly worse (0.154 vs 0.167, p > .05), while the causal mask still costs 0.049<!--calc-->. What the evidence supports is that attending to later EEG matters; that excluding earlier EEG helps is shown on one corpus only, by 4.3%<!--calc-->.

The released code does not implement the described restriction. Its mask keeps only strictly later keys, so the current sample is excluded (models/adt_env.py:61), while the paper's equation, Mask(i,j) = 0 for i ≥ j, is the causal pattern. The 16-sample temporal convolution and the kernel-3 feed-forward convolutions use 'same' padding (lines 8, 66), so each output already mixes about 7 earlier EEG samples, roughly 110 ms at 64 Hz, from the front end alone<!--calc-->. A [later] attention classifier enforces the direction strictly, with anticausal convolutions on its EEG branch [[7]](#ref-7). Verdict: standard: a known convention carried into a new block, with a result over the best prior system within the spread of retraining (below).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to narrated stories | Listening | – | standard |
| M02 Training-only supervision | Stimulus envelope (gammatone, power 0.6) | Speech envelope | – | standard |
| M03 Training and adaptation | One model over subjects, no subject input | Subject-independent model | – | standard |
| M04 Use-time action | Listening only | Listening | – | standard |
| M05 Sensors | 64-channel scalp EEG, 85 + 18 subjects | 64-channel scalp EEG | – | standard |
| M06 Processing and decoding | EEGNet-style front end plus anticausally masked transformer | Convolutional or fully connected network (of 9) (6) | 0.170 r SparrKULee seen subjects, 2026 [[3]](#ref-3) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Speech envelope | Envelope | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus envelope | Stimulus envelope | – | standard |
| M12 Evaluation | Held-out segments plus unseen DTU listeners; one run per model | Unseen-subject test | – | standard |
| M13 Device and cost | Offline, GPU | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- The lead over HappyQuokka. ADT's 0.009 margin comes from one network per model, with no seeds reported (Results, Experiment 2). Two retrainings of VLAAI on the same corpus differ by 0.023 (0.130 here, 0.153 in [[3]](#ref-3))<!--calc-->, more than the margin, and the authors removed HappyQuokka's "feature injections related to identity" (Methods). The Discussion's claim that HappyQuokka tends to "overlook the speech–brain mapping" rests on 0.161 versus 0.159.
- The frequency-band reading. Kernels are zeroed in the trained network without retraining (Experiment 3). Removing any single kernel lowers r from 0.168 to between 0.0818 and 0.1078 (Table 1), a 36% to 51% drop<!--calc-->. The high-band pair (0.0683) and the low-band triple (0.0696) differ by 0.0013 against subject SDs near 0.034, and no test is reported<!--calc-->. "Low- and high-frequency EEG are more critical" (Abstract) therefore rests on the mid-band group (0.0842) alone.
- Interpretability as an advantage. Reading a convolutional decoder through its first-layer weights is what Ciccarelli et al. did in 2019 [[5]](#ref-5). The authors concede that the spatial readings "remain somewhat subjective" (Discussion). Prefrontal kernels that resemble eye-movement components (Fig. 7) are read as noise removal. Ocular activity that tracks the story is the untested alternative.

## What the field needs next

- M06: ADT with strict anticausality (zero-padded convolutions and a mask that keeps the current sample) against a symmetric window of equal span, over at least three seeds.
- M12: the official ICASSP 2023 regression test sets, held-out stories and held-out subjects, with HappyQuokka retrained with its subject conditioner.
- M06: band importance by retraining on band-stopped EEG, not by zeroing kernels in a trained network.

## Questions for the authors

- Which mask produced the reported scores: the equation's (keys j ≤ i) or the released code's (keys j > i only)?
- Were the embedding size and the block count chosen on validation or test segments?
- How many training runs lie behind each value in Figs. 5 and 6, and what is their spread?

## Appendix: literature search

- M06 eeg-speech-envelope-decoder-architecture Inclusion rule: neural networks that regress the speech envelope or another continuous speech representation (mel spectrogram, waveform) from scalp EEG recorded during listening; linear backward decoders, CCA and mutual-information decoders, match/mismatch and attention classifiers, encoding models, imagined or produced speech, MEG, fMRI, intracranial recordings, reviews and neurophysiology studies excluded; versions merged. Prior = before 2024-04; [concurrent] 2024-04 to 2025-04; [later] after (target first public 2024-10). Keyword matches: 165 unique studies (7345 slot-filled), all 279 candidates decided: 15 included, 254 excluded, 7 merged versions, 3 entries of the target. Prior studies: 9, of which 4 are in the collection (Ciccarelli 2019, Zhang 2020, an infant CNN study 2021, VLAAI 2022) and 5 have designs from their descriptions (de Taillez 2017, Thornton 2022, Xu 2022a, Xu/Zhang 2022b, HappyQuokka 2023). [concurrent]: 5 (FESDE, a cross-attention WaveNet, a contrastive transformer, SDN-Net, SSM2Mel); [later]: 6. Designs of the 9 prior studies: convolutional or fully connected 6, transformer 2, recurrent 1; EEG span crossing the stimulus sample both ways 1 (VLAAI), one fixed 250 ms segment 1 (Ciccarelli), span not classified 7. Of the target's own references, Krishna 2020 (EEG while speaking), two music studies, stereotactic and ECoG studies, a classifier, linear, CCA and mutual-information methods and toolboxes are excluded; Zhou 2022 (spectrogram from EEG) is excluded from the count: the citation does not state a listening task. Linear backward decoders or CCA: 27 of 33 envelope decoders before 2022-03 in the same table. Read in full: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[3]](#ref-3), [[7]](#ref-7). Known-item recall 1.0 (2 of 2).
- Code consulted for conditions the text omits: github.com/ruix6/ADT_Network, commit e31ad25.

## References

Numbered by first citation. BibTeX in the same order and keys: [adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals.bib](adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals.bib).

1. <a id="ref-1"></a>Liu, R., Liu, C., Cui, D., Zhang, H., Xu, X., Duan, Y., et al. “ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals.” *Trends in Hearing*, 2024, 28, 23312165241282872. doi:[10.1177/23312165241282872](https://doi.org/10.1177/23312165241282872). Target. Published online 2024-10-14 (PMC11489951). [wiki: doi-10.1177-23312165241282872](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1177-23312165241282872/article.md) [wiki: pmc-11489951-adt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11489951-adt/article.md) [wiki: pmc-11489951-adt-envelope](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11489951-adt-envelope/article.md)
2. <a id="ref-2"></a>Piao, Z., Kim, M., Yoon, H., Kang, H. “HappyQuokka System for ICASSP 2023 Auditory EEG Challenge.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-2. doi:[10.1109/ICASSP49357.2023.10095477](https://doi.org/10.1109/ICASSP49357.2023.10095477). arXiv:[2305.06806](https://arxiv.org/abs/2305.06806). Prior; cited by the target and retrained by it as a baseline; winner of the 2023 challenge regression task.
3. <a id="ref-3"></a>Thakkar, K., Elhilali, M. “DECAF: Dynamic Envelope Context-Aware Fusion for Speech-Envelope Reconstruction from EEG.” *ICASSP 2026 - 2026 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026, 1-5. doi:[10.1109/ICASSP55912.2026.11461383](https://doi.org/10.1109/ICASSP55912.2026.11461383). arXiv:[2602.19395](https://arxiv.org/abs/2602.19395). Later; retrains HappyQuokka and VLAAI on SparrKULee. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decaf-dynamic-envelope-context-aware-fusion-for-speech-envelope-reconstruction-from-eeg) [wiki: arxiv-2602.19395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19395/article.md)
4. <a id="ref-4"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13(1), 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Prior; cited by the target and used as its baseline; first public as bioRxiv preprint 10.1101/2022.09.28.509945. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)
5. <a id="ref-5"></a>Ciccarelli, G., Nolan, M., Perricone, J., Calamia, P. T., Haro, S., O'Sullivan, J., et al. “Comparison of Two-Talker Attention Decoding from EEG with Nonlinear Neural Networks and Linear Methods.” *Scientific Reports*, 2019, 9(1), 11538. doi:[10.1038/s41598-019-47795-0](https://doi.org/10.1038/s41598-019-47795-0). Prior; cited by the target. [wiki: doi-10.1038-s41598-019-47795-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-019-47795-0/article.md)
6. <a id="ref-6"></a>Vanthornhout, J., Decruy, L., Wouters, J., Simon, J. Z., Francart, T. “Speech Intelligibility Predicted from Neural Entrainment of the Speech Envelope.” *Journal of the Association for Research in Otolaryngology*, 2018, 19(2), 181-191. doi:[10.1007/s10162-018-0654-z](https://doi.org/10.1007/s10162-018-0654-z). Prior; linear backward decoder with a post-stimulus integration window. [wiki: pmc-5878153-entrainment](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5878153-entrainment/article.md)
7. <a id="ref-7"></a>Garcia-Ugarte, I., Eguinoa, R., San Martin, R., Paternain, D., Vidaurre, C. “CA-TCN: A Causal-Anticausal Temporal Convolutional Network for Direct Auditory Attention Decoding.” *arXiv preprint*, 2026. arXiv:[2603.26394](https://arxiv.org/abs/2603.26394). Later; attention classifier, outside the regression population; design comparison only. [later] [wiki: arxiv-2603.26394-catcn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.26394-catcn/article.md)

# DECAF: Dynamic Envelope Context-Aware Fusion for Speech-Envelope Reconstruction from EEG

Thakkar K, Elhilali M. ICASSP 2026, pp. 1-5 (arXiv preprint 2026). [doi:10.1109/ICASSP55912.2026.11461383](https://doi.org/10.1109/ICASSP55912.2026.11461383) · [arXiv:2602.19395](https://arxiv.org/abs/2602.19395)

## Verdict

At first public (February 2026) DECAF's mean Pearson r of 0.170 on held-out speech of SparrKULee training subjects [[1]](#ref-1) was level with, not above, the 0.168 of the earlier ADT network on the same corpus [[2]](#ref-2), and it is still the latest value under that condition (Appendix); on the official challenge test set for seen subjects a 2025 contrastive model scores 0.1992 [[3]](#ref-3), under a different split. The one changed component, the decoder (M06), is standard: VLAAI already fed earlier predictions into the current output [[4]](#ref-4), a baseline the paper uses while calling the field stateless. The 0.008 lead over the retrained HappyQuokka<!--calc--> is not traced to the temporal prior: in the released code DECAF also receives 3.5 s of earlier EEG, and the baseline lacks its subject conditioner. Evaluation (M12) is behind: 8 of 11 earlier network regressors test listeners unseen in training (Appendix); the paper tests training subjects only, yet claims the state of the art on a challenge task that scores both. The "fully causal", online-ready framing is unsupported (code; §4).

## Against the field, component by component

### M06 Decoding: temporal prior fused with the EEG estimate

**Usual approach:** Of 11 earlier networks that regress the speech envelope, mel spectrogram or waveform from listening EEG, 10 map an EEG window directly to the output, ADT [[2]](#ref-2) and the contrastive transformer [[3]](#ref-3) among them; VLAAI integrates "predictions for previous timesteps" through an output context layer, a 10% gain in median score in its ablation [[4]](#ref-4); none mixes in a separate envelope forecaster through a learned gate (Appendix). DECAF gates a forecast from the previous window into the current estimate.

**State of the art:** ADT's 0.168 (2024; subject-independent, mean of per-subject r) [[2]](#ref-2) is the best earlier value under the paper's condition; DECAF's 0.170 ties it, and no later work reports this condition (Appendix).

The paper says earlier models "do not, as a rule, explicitly model the autoregressive structure of the speech envelope itself" (§2); its own VLAAI baseline does [[4]](#ref-4), and the authors credit Kalman filters in motor BCIs for the principle (§2).

The lead is 0.170 against 0.162, a 4.9% relative gain<!--calc-->, d = 0.38 across subjects (Table 1, §4). The forecaster alone scores 0.016 (§4). The EEG branch inside DECAF scores 0.117 (§4), below the same architecture trained alone (0.162, Table 1). Each DECAF test example carries 3.5 s of earlier EEG beside the present window (code), while baselines see 3 s windows (§3.1). Verdict: standard.

### M12 Evaluation: training subjects only

**Usual approach:** 8 of the 11 earlier network regressors test unseen subjects (Appendix), e.g. VLAAI on 26 held-out subjects [[4]](#ref-4), ADT on DTU listeners [[2]](#ref-2) and the contrastive transformer [[3]](#ref-3). DECAF evaluates "exclusively on the unseen-stimulus test set" of training subjects (§3.1).

**State of the art:** On held-out subjects of the ICASSP 2023 regression test set the best earlier value is 0.1301 (2025), against 0.1992 for seen subjects [[3]](#ref-3).

The challenge test set "consists of two parts: held-out stories and held-out subjects" [[3]](#ref-3); the Task 2 claim (§1) rests on the first, scored on the public split (code). Yardstick: the best comparable work, which reports both. The baseline is weaker than its source: the code builds HappyQuokka without the subject conditioner that gave the original a 13% gain on the within-subject set [[3]](#ref-3); applied to 0.162 that gives 0.183, above DECAF's 0.170<!--calc-->. Each model was trained once (§3.1); later work on this benchmark averages 16 trained models because initialisation moves results [[3]](#ref-3). These gaps undo the conclusion that DECAF beats the previous state of the art. Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to narrated stories | Listening | – | standard |
| M02 Training-only supervision | Stimulus envelope; true past envelope fed in training | Speech envelope | – | standard |
| M03 Training and adaptation | One model over subjects, no subject conditioner | Subject-independent model | – | standard |
| M04 Use-time action | Listening only | Listening | – | standard |
| M05 Sensors | 64-channel scalp EEG, 85 subjects | 64-channel scalp EEG | – | standard |
| M06 Processing and decoding | EEG transformer plus GRU envelope forecaster, gated fusion | Direct mapping (of 11) (10) | 0.168 r SparrKULee, 2024 [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Speech envelope | Envelope | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus envelope | Stimulus envelope | – | standard |
| M12 Evaluation | Training subjects only, one run per model | Unseen-subject test (of 11) (8) | 0.1301 r held-out subjects, 2025 [[3]](#ref-3) | behind |
| M13 Device and cost | Offline, GPU | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- "A fully causal architecture that relies only on the history of the EEG signal" (§1): the EEG branch's self-attention has no mask (code), so early samples of each window use EEG up to 3 s later, beyond the 500 ms shift (§3.1).
- The forecaster takes "the model's own previous output" (§3.2), but the code feeds the EEG branch's estimate on the previous window, and training and validation always supply the true past envelope. DECAF-Oracle (0.200, Table 1) is thus the training condition, not an upper bound.
- Inconsistencies: a 3 s window (§3.2) against a 3.5 s forecast (§3.2) and 3.5 s test windows (code); Eq. 5 weights L1 by 1 and Pearson r by 0.2, the repository notes the reverse; the Oracle is a mean in Table 1 and a "median" in §4.
- Fig. 3 credits the forecaster with restoring high-frequency power, yet alone it tracks the envelope at r = 0.016 (§4); the authors note the advantage disappears at -10 dB EEG noise (§4).

## What the field needs next

- M06: equal EEG span for all models, and DECAF with the forecaster replaced by the past-window EEG estimate, to isolate the prior.
- M06: train the forecaster on its own past estimates (scheduled sampling) and report the gate weights over time.
- M12: the official test sets, held-out subjects included, three or more seeds per model, and HappyQuokka with its conditioner.
- M13: a sample-causal variant with masked attention and stated look-ahead.

## Questions for the authors

- How many training runs lie behind each Table 1 value?
- Were all models scored on the same segments: 3 s windows (§3.1) or the 3.5 s halves of 7 s windows in the code?
- At test time, is the context the fused previous output or the EEG estimate on the previous window?
- How do DECAF and the baselines score on held-out subjects?

## Appendix: literature search

- M06 eeg-speech-regression-network-output-feedback. Inclusion rule: neural networks that regress a continuous speech representation (envelope, mel spectrogram or waveform) from scalp EEG recorded during listening; linear backward decoders, match/mismatch and attention classifiers, encoding models, imagined or produced speech, MEG, fMRI, intracranial recordings, reviews and neurophysiology studies excluded; versions merged. Prior = before 2025-08; [concurrent] 2025-08 to 2026-08; [later] after (target first public 2026-02). Pattern match: 31 unique studies, plus 102 matches of an output-feedback keyword scan over the main text; every candidate decided (include 15 keys, merged to 11 prior, 2 [concurrent], 1 [later] studies; the rest excluded). Prior studies: Ciccarelli 2019, Zhang 2020, an infant CNN study 2021, VLAAI 2022, FESDE 2024, a cross-attention WaveNet 2024, ADT 2024, the contrastive transformer 2024, SDN-Net 2025, SSM2Mel 2025, DMF2Mel 2025. Designs: direct mapping 10 of 11; earlier predictions fed back 1 of 11 (VLAAI); separate forecaster with a learned gate 0 of 11. Cited by the target and absent from the collection: Zhang et al. 2022 (LSTM), Xu et al. 2022 (transformer), Piao et al. 2023 (HappyQuokka), Thakkar et al. 2024 (same group); direct mappings per the target (§2). Recall sample: 30 of the 102 output-feedback matches inspected, none an EEG speech regressor. Read in full: [[4]](#ref-4), [[2]](#ref-2), [[3]](#ref-3). Known-item recall 1.0 (6 of 6).
- M12 eeg-speech-regression-network-test-subjects. Inclusion rule: the M06 population. Unseen-subject test 8 of 11 (Zhang 2020, VLAAI, FESDE, the WaveNet study, ADT, the contrastive transformer, SDN-Net, DMF2Mel); training subjects only 3 of 11. Read in full: [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [decaf-dynamic-envelope-context-aware-fusion-for-speech-envelope-reconstruction-from-eeg.bib](decaf-dynamic-envelope-context-aware-fusion-for-speech-envelope-reconstruction-from-eeg.bib).

1. <a id="ref-1"></a>Thakkar, K., Elhilali, M. “DECAF: Dynamic Envelope Context-Aware Fusion for Speech-Envelope Reconstruction from EEG.” *ICASSP 2026 - 2026 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026, 1-5. doi:[10.1109/ICASSP55912.2026.11461383](https://doi.org/10.1109/ICASSP55912.2026.11461383). arXiv:[2602.19395](https://arxiv.org/abs/2602.19395). Target. First public as arXiv 2602.19395v1 (2026-02-23); ICASSP 2026 proceedings. [wiki: arxiv-2602.19395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19395/article.md)
2. <a id="ref-2"></a>Liu, R., Liu, C., Cui, D., Zhang, H., Xu, X., Duan, Y., et al. “ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals.” *Trends in Hearing*, 2024, 28, 23312165241282872. doi:[10.1177/23312165241282872](https://doi.org/10.1177/23312165241282872). Prior; not cited by the target; retrains HappyQuokka, VLAAI and other baselines on SparrKULee. [wiki: doi-10.1177-23312165241282872](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1177-23312165241282872/article.md) [wiki: pmc-11489951-adt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11489951-adt/article.md) [wiki: pmc-11489951-adt-envelope](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11489951-adt-envelope/article.md)
3. <a id="ref-3"></a>Bollens, L., Accou, B., Van hamme, H., Francart, T. “Contrastive representation learning with transformers for robust auditory EEG decoding.” *Scientific Reports*, 2025, 15, 28744. doi:[10.1038/s41598-025-13646-4](https://doi.org/10.1038/s41598-025-13646-4). Prior; not cited by the target; preprint Research Square 10.21203/rs.3.rs-5013011/v1 (2024-10); scores the official ICASSP 2023 test sets. [wiki: scirep-13646-eegcontrast](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/scirep-13646-eegcontrast/article.md)
4. <a id="ref-4"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13(1), 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Prior; cited by the target and used as its baseline; first public as bioRxiv preprint 10.1101/2022.09.28.509945 (2022-09-30). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)

# From pronounced to imagined: improving speech decoding with multi-condition EEG data

Denise Alonso-Vázquez, Omar Mendoza-Montoya, Ricardo Caraza, Hector R. Martinez, Javier M. Antelis. Frontiers in Neuroinformatics 19:1583428, 2025. [doi:10.3389/fninf.2025.1583428](https://doi.org/10.3389/fninf.2025.1583428)

## Verdict

The paper [[1]](#ref-1) has no shared measure with earlier work, and its result is weaker than the closest prior: adding each participant's overt EEG to EEGNet training moved five-word accuracy from 30.40% to 31.68%, a difference the authors find not significant, where the earlier four-word study [[2]](#ref-2) saw the same network fall from 34.13% to 33.65% with overt EEG and only a purpose-built autoencoder gain 7.42 points to 48.41%; that is still the position today. The one changed component, putting overt-speech data into the imagined-speech decoder, is standard: 8 of 36 earlier studies that record both conditions already did it, 6 of them with scalp EEG (Appendix). The paper's real contribution is a larger cohort (24 participants against 8) showing small binary-pair gains of 3 to 5.17 points in 4 of 10 pairs. Those gains are not separated from a plain increase in training trials, because the mixed condition adds the overt trials on top of the same imagined ones. The pooling of other participants' overt data did not help, which repeats the speaker-independent null result of [[3]](#ref-3).

## Against the field, component by component

### M03 Training and adaptation: overt data in the imagined decoder

**Usual approach:** 19 of 36 earlier imagined-speech decoders that also record an overt condition train on imagined trials only and analyse overt speech separately; 8 apply an overt-trained model to imagined trials and 8 put overt data into imagined training (Appendix). The paper takes the third route with an unchanged EEGNet, adding all of the participant's overt trials to 80% of the imagined trials.

**State of the art:** on scalp EEG the best earlier gain from overt data is the convolutional autoencoder of [[2]](#ref-2) (2021): 48.41% on four imagined words against 40.99% without overt features, 8 subjects, within-subject five-fold cross-validation repeated four times. The [concurrent] overt-trained BiLSTM of [[4]](#ref-4), fine-tuned on 15% to 30% of each participant's covert EEG, reports 79.82% on five commands with 15 participants, on other data.

The design is not new. [[2]](#ref-2) tested exactly this arm, EEGNet with and without overt EEG, and found that accuracy dropped (34.13% to 33.65%, and 32.59% to 28.52% for CSP with LDA); [[5]](#ref-5) found no significant gain from overt-only training on scalp EEG, and [[3]](#ref-3) found none from adding articulated-speech EEG to speaker-independent vowel training (24.8% baseline against 20% chance). The authors themselves note that the 7.42-point gain of [[2]](#ref-2) came only with the autoencoder (Sec. 4). Against that background the paper's five-class result is a replication of the null, and its binary gains are positive EEGNet evidence the earlier study lacked, with an effect smaller than the 7.42 points earned by the transfer-specific model. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt and imagined cued words, one session | Cued production | – | standard |
| M02 Training-only supervision | Prompted word labels | Prompt labels | – | standard |
| M03 Training and adaptation | Own overt EEG added to imagined training | Imagined-only, of 36 (19) | – | standard |
| M04 Use-time action | 5 Spanish words, imagined, offline | Closed-set words | – | standard |
| M05 Sensors | 32-channel scalp EEG, visual cue | Scalp EEG | – | standard |
| M06 Processing and decoding | EEGNet, 0-0.5 s epoch | Compact CNN or CSP | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | Word or word-group class | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Prompted word as label | Prompt labels | – | standard |
| M12 Evaluation | Within-participant 5-fold CV, permutation chance | Within-participant CV | – | standard |
| M13 Device and cost | Offline, 24 healthy adults | Offline, healthy | – | standard |

## Where the claims outrun the evidence

- **Training-set size, not speech mode, may carry the gain.** In each word pair the imagined-only model sees 80% of 80 imagined trials, the mixed model the same 64 plus 80 overt trials, so 144 against 64 before exclusions<!--calc-->. No condition holds the total fixed (Sec. 2.6, Table 1), so the 74.16% against 68.99% on si–comida (Sec. 3.2.1) is not attributable to overt speech rather than to more trials.
- **Robustness is inferred from threshold counts.** More participants exceed 70% on si–comida with mixed training (15 against 10), yet the best participant drops from 95% to 88.75% (Sec. 3.2.1, Fig. 7). The authors note the drop (Sec. 4); "robustness" needs a test, not a count.
- **Significance criteria disagree.** The methods fix α = 0.01 for the Wilcoxon tests, while the results and figure captions mark p < 0.05 (Sec. 2.8.1, Sec. 3.2.1). The four significant pairs and the 3.22-point short-versus-long gain (67.58% to 70.80%, Sec. 3.2.2) are stated only at the looser level.
- **The shared window is also a visual window.** The 0–500 ms classification window is justified by similar early ERPs in both conditions (Sec. 3.1), but the word is on screen in both. Both conditions share visual word responses, and the proposed word-length effect (Sec. 4) is confounded with printed length. The authors concede that removing visual cues could give purer speech signals (Sec. 4).
- **The multi-subject scenario is described two ways:** overt data from all participants (Sec. 2.6) or from all other participants (Table 1).

## What the field needs next

- M03: a size-matched comparison, imagined-only training with the same number of trials as imagined plus overt, or overt trials replacing part of the imagined set at a fixed total, run over repeated splits.
- M03: a calibration curve, overt pretraining plus growing shares of each participant's imagined trials, judging the overt route by the recording time it saves, which the authors concede their best scenario does not do (Sec. 4).
- M05: the same paradigm with auditory or fixed-symbol cues, to separate speech-related from visual word responses in the 0–500 ms window.
- M12: a held-out-session or held-out-participant test for the pooled overt data, the condition under which [[3]](#ref-3) saw no gain.

## Questions for the authors

- Were the five folds stratified by class and separated by block, or drawn from shuffled trials of one session?
- What random seeds were used, and how much do the fold-averaged accuracies vary when training is repeated?
- Which data selected the epochs, the checkpoints and the scenario-specific F1 and D values reported in the supplement?
- Does the multi-subject training set include the target participant's own overt trials?
- Do the binary gains survive at α = 0.01, the level stated in the methods?

## Appendix: literature search

M03 overt-to-imagined-neural-transfer. Inclusion rule: decoders (classification or reconstruction) of imagined, covert or inner speech from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical) in studies that also record an overt condition; design compared: how overt data enter the imagined decoder (none; an overt-trained model applied to imagined trials; overt data used in imagined training). Reviews, perception studies, speaker identification and studies without an overt condition are excluded; attempted speech by paralysed participants is not overt speech; versions counted once; prior = first public before 2024-12, [concurrent] 2024-12 to 2025-12.

- Counts: 1,526 slot-filled studies for the training slot; 328 unique studies with keyword matches for the topic. The topic table's 2023-08 population (27 studies plus [[5]](#ref-5)) was extended by a screen of 24 candidates dated 2023-01 to 2024-11 (8 included, 16 excluded, among them the target and 2 [concurrent] works)<!--calc-->.
- Prior population: 36 unique studies (35 with records plus one cited work), 6 further records date unresolved. Designs (pattern match tier, unique studies): imagined trials only 19; overt-trained model applied to imagined trials 8 (one by citation); overt data in imagined training 8, of which 6 use scalp EEG; other cross-condition decoding 1.
- Usual design: imagined trials only, 19 of 36 (pattern match).
- Read at the matching passage: [[2]](#ref-2) (Table 1, Sec. 3), [[3]](#ref-3) (Abstract, Sec. 4), [[4]](#ref-4) [concurrent] (Abstract, Sec. III.C).
- Known-item recall: 1.0 (3 of 3 works the target cites on overt and imagined decoding that have records).

## References

Numbered by first citation. BibTeX in the same order and keys: [from-pronounced-to-imagined-improving-speech-decoding-with-multi-condition-eeg-data.bib](from-pronounced-to-imagined-improving-speech-decoding-with-multi-condition-eeg-data.bib).

1. <a id="ref-1"></a>Alonso-Vázquez, D., Mendoza-Montoya, O., Caraza, R., Martinez, H. R., Antelis, J. M. “From pronounced to imagined: improving speech decoding with multi-condition EEG data.” *Frontiers in Neuroinformatics*, 2025, 19, 1583428. doi:[10.3389/fninf.2025.1583428](https://doi.org/10.3389/fninf.2025.1583428). Target. Published 2025-06-27. [wiki: doi-10.3389-fninf.2025.1583428](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fninf.2025.1583428/article.md) [wiki: pmc-12245923-imaginedeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12245923-imaginedeeg/article.md) [wiki: pmc-12245923-multicond](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12245923-multicond/article.md) [wiki: pmc-12245923-pron2img-eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12245923-pron2img-eeg/article.md)
2. <a id="ref-2"></a>Lee, D., Kim, S., Lee, S. “DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder.” *arXiv*, 2021. arXiv:[2107.07064](https://arxiv.org/abs/2107.07064). Prior; published as ToiNET, IEEE SMC 2023, doi 10.1109/SMC53992.2023.10394004 (the target's reference). [wiki: arxiv-2107-07064-dal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107-07064-dal/article.md) [wiki: arxiv-2107.07064](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.07064/article.md)
3. <a id="ref-3"></a>Bras, C., Patel, T., Scharenborg, O. “Using articulated speech EEG signals for imagined speech decoding.” *Interspeech 2024*, 2024, 407-411. doi:[10.21437/Interspeech.2024-1289](https://doi.org/10.21437/Interspeech.2024-1289). Prior. [wiki: isca-bras24-articeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bras24-articeeg/article.md)
4. <a id="ref-4"></a>Duraisamy, S., Dubiel, M., Rekrut, M., Leiva, L. A. “Transfer Learning for Covert Speech Classification Using EEG Hilbert Envelope and Temporal Fine Structure.” *arXiv*, 2025. arXiv:[2502.04132](https://arxiv.org/abs/2502.04132). Concurrent. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transfer-learning-for-covert-speech-classification-using-eeg-hilbert-envelope-and-temporal-fine-) [wiki: arxiv-2502-04132-covtr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502-04132-covtr/article.md) [wiki: arxiv-2502.04132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.04132/article.md)
5. <a id="ref-5"></a>Rekrut, M., Selim, A. M., Krüger, A. “Improving Silent Speech BCI Training Procedures Through Transfer from Overt to Silent Speech.” *2022 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2022, 2650-2656. doi:[10.1109/SMC53654.2022.9945447](https://doi.org/10.1109/SMC53654.2022.9945447). Prior; cited by the target.

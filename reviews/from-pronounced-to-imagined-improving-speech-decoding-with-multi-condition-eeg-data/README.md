# From pronounced to imagined: improving speech decoding with multi-condition EEG data

Denise Alonso-Vázquez, Omar Mendoza-Montoya, Ricardo Caraza, Hector R. Martinez, Javier M. Antelis. Frontiers in Neuroinformatics 19:1583428, 2025. [doi:10.3389/fninf.2025.1583428](https://doi.org/10.3389/fninf.2025.1583428)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt and imagined cued words, one session | Cued production |  | ● Standard (Overt block added.) |
| M02 Teacher signal | Prompted word labels | Prompt labels |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Own overt EEG added to imagined training | Imagined-only, of 37 | 22 of 8,995 | ● Standard (Overt-in-training has priors.) |
| M04 Use-time act | 5 Spanish words, imagined, offline | Closed-set words |  | ● Standard (Unchanged.) |
| M05 Sensing | 32-channel scalp EEG, visual cue | Scalp EEG |  | ● Standard (Visual word cue on screen.) |
| M06 Decoding | EEGNet, 0-0.5 s epoch | Compact CNN or CSP |  | ● Standard (Unchanged.) |
| M07 Runtime aids | None | None |  | ● Standard (Unchanged.) |
| M08 Output | Word or word-group class | Class label |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Prompted word as label | Prompt labels |  | ● Standard (Imagery unobserved.) |
| M12 Evaluation | Within-participant 5-fold CV, permutation chance | Within-participant CV |  | ● Standard (No equal-size control.) |
| M13 Hardware & limits | Offline, 24 healthy adults | Offline, healthy |  | ● Standard (Unchanged.) |

</details>

## Verdict

The paper [[1]](#ref-1) shares no dataset or number with earlier work, then or today; on the one matched arm, EEGNet with and without overt EEG, its result is the better one: five-word accuracy moved from 30.40% to 31.68% (not significant) and 4 of 10 binary pairs gained significantly, where the earlier four-word study [[2]](#ref-2) saw EEGNet fall from 34.13% to 33.65%, and the larger 7.42-point gain there (to 48.41%) came from a transfer-specific autoencoder on other data. The one changed component, putting overt-speech data into the imagined-speech decoder, is standard: 6 of 37 earlier studies that record both conditions already did it, all with scalp EEG (Appendix). The paper's real contribution is a larger cohort (24 participants against 8) showing small binary-pair gains of 3 to 5.17 points in 4 of 10 pairs. Those gains are confounded with a plain increase in training trials, because the mixed condition adds the overt trials on top of the same imagined ones (Table 1). The authors report that pooling other participants' overt data did not help (Sec. 4), consistent with the speaker-independent null result of [[3]](#ref-3) under a different protocol.

## Against the field, component by component

### M03 Training and adaptation: overt data in the imagined decoder

**Usual approach:** of 37 earlier imagined-speech decoders that also record an overt condition, 22 train on imagined trials only, 8 apply an overt-trained model to imagined trials and 6 put overt data into imagined training (Appendix). The paper takes the third route with an unchanged EEGNet, adding all of the participant's overt trials to 80% of the imagined trials.

**State of the art:** on scalp EEG the best earlier gain from overt data is the convolutional autoencoder of [[2]](#ref-2) (2021): 48.41% on four imagined words against 40.99% without overt features, 8 subjects, within-subject five-fold cross-validation repeated four times. The [concurrent] overt-trained BiLSTM of [[4]](#ref-4), fine-tuned on 15% to 30% of each participant's covert EEG, reports 79.82% on five commands with 15 participants, on other data.

The design is not new: [[5]](#ref-5) added spoken-speech EEG to imagined phoneme models, and [[2]](#ref-2) tested exactly this arm, EEGNet with and without overt EEG, and found that accuracy dropped (34.13% to 33.65%, and 32.59% to 28.52% for CSP with LDA). By the target's account (Sec. 4), [[6]](#ref-6) found no significant gain from overt-only training on scalp EEG, and [[3]](#ref-3) found none from adding articulated-speech EEG to speaker-independent vowel training (24.8% baseline against 20% chance). The authors note this themselves (Sec. 4). Against that background the paper's five-class result is a null, and its binary gains are positive EEGNet evidence the earlier study lacked, with an effect smaller than the 7.42 points earned by the transfer-specific model. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt and imagined cued words, one session | Cued production | – | standard |
| M02 Training-only supervision | Prompted word labels | Prompt labels | – | standard |
| M03 Training and adaptation | Own overt EEG added to imagined training | Imagined-only, of 37 (22) | – | standard |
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

- **Training-set size, not speech mode, may carry the gain.** In each word pair the imagined-only model sees 80% of 80 imagined trials, the mixed model the same 64 plus 80 overt trials, so 144 against 64 before exclusions<!--calc-->. No condition holds the total fixed (Sec. 2.6, Table 1), so the 74.16% against 68.99% on si–comida (Sec. 3.2.1) is confounded with the effect of more trials. Size alone is not shown either: the much larger multi-subject overt set did not help (Sec. 4).
- **Robustness is inferred from threshold counts.** More participants exceed 70% on si–comida with mixed training (15 against 10), yet the best participant drops from 95% to 88.75% (Sec. 3.2.1, Fig. 7). The authors note the drop (Sec. 4).
- **Significance criteria disagree.** The methods fix α = 0.01 for the Wilcoxon tests, while the results and figure captions mark p < 0.05 (Sec. 2.8.1, Sec. 3.2.1); the chance thresholds are set at 0.05 by design, so the conflict concerns the Wilcoxon comparisons only. The four significant pairs and the 3.22-point short-versus-long gain (67.58% to 70.80%, Sec. 3.2.2) are stated only at the looser level<!--calc-->.
- **The shared window is also a visual window.** The 0–500 ms classification window is justified by similar early ERPs in both conditions (Sec. 3.1), but the word is on screen in both. Both conditions share visual word responses, and the proposed word-length effect (Sec. 4) is confounded with printed length. The authors concede that removing visual cues could give purer speech signals (Sec. 4).
- **The multi-subject scenario is described two ways:** overt data from all participants (Sec. 2.6) or from all other participants (Table 1).

## What the field needs next

- M03: a size-matched comparison, imagined-only training with the same number of trials as imagined plus overt, or overt trials replacing part of the imagined set at a fixed total, run over repeated splits.
- M03: a calibration curve, overt pretraining plus growing shares of each participant's imagined trials, judging the overt route by the recording time it saves, which the authors concede their best scenario does not do (Sec. 4).
- M05: auditory or fixed-symbol cues, to separate speech from visual word responses at 0–500 ms.
- M12: a held-out-session or held-out-participant test for the pooled overt data; every evaluation here is subject-dependent (Table 1), while [[3]](#ref-3) saw no gain speaker-independently.

## Questions for the authors

- Were the folds stratified by class and separated by block?
- What random seeds were used, and how much do the fold-averaged accuracies vary when training is repeated?
- Which data selected the checkpoints and the F1 and D values?
- Does the multi-subject training set include the target participant's own overt trials?
- Do the binary gains survive at α = 0.01, the level stated in the methods?

## Appendix: literature search

M03 overt-to-imagined-neural-transfer. Inclusion rule: decoders (classification or reconstruction) of imagined, covert or inner speech from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical) in studies that also record an overt condition; design compared: how overt data enter the imagined decoder (none; an overt-trained model applied to imagined trials; overt data used in imagined training). Reviews, perception studies, speaker identification and studies without an overt condition are excluded; attempted speech by paralysed participants is not overt speech; versions counted once; prior = first public before 2024-12, [concurrent] 2024-12 to 2025-12.

- Counts: 1,526 slot-filled studies for the training slot; 328 unique studies with keyword matches for the topic. The topic table's 2023-08 population (27 studies plus [[6]](#ref-6)) was extended by a screen of 24 candidates dated 2023-01 to 2024-11 (8 included, 16 excluded, among them the target and 2 [concurrent] works) and by [[5]](#ref-5), cited by one member<!--calc-->.
- Prior population: 37 unique studies (35 with records plus two cited works), 6 further records date unresolved. Designs (pattern match tier, unique studies): imagined trials only 22; overt-trained model applied to imagined trials 8 (one by citation); overt data in imagined training 6 (one by citation), all scalp EEG and each checked in its source; other cross-condition decoding 1. Three studies first matched as overt data in training decode imagined speech on its own (two MEG studies with ImageNet pretraining, one EEG study using only the imagined interval) and are counted as imagined only.
- Same-group prior: [[7]](#ref-7), overt-only decoding of the same recordings, excluded (no imagined-speech decoder).
- Usual design: imagined trials only, 22 of 37 (pattern match).
- Read at the matching passage: [[2]](#ref-2) (Table 1, Sec. 3), [[3]](#ref-3) (Abstract, Sec. 4), [[4]](#ref-4) [concurrent] (Abstract, Sec. III.C).
- Known-item recall: 1.0 (3 of 3 works the target cites on overt and imagined decoding that have records).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Alonso-Vázquez, D., Mendoza-Montoya, O., Caraza, R., Martinez, H. R., Antelis, J. M. “From pronounced to imagined: improving speech decoding with multi-condition EEG data.” *Frontiers in Neuroinformatics*, 2025, 19, 1583428. doi:[10.3389/fninf.2025.1583428](https://doi.org/10.3389/fninf.2025.1583428). Target. Published 2025-06-27. [wiki: doi-10.3389-fninf.2025.1583428](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fninf.2025.1583428/article.md) [wiki: pmc-12245923-imaginedeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12245923-imaginedeeg/article.md) [wiki: pmc-12245923-multicond](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12245923-multicond/article.md) [wiki: pmc-12245923-pron2img-eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12245923-pron2img-eeg/article.md)
2. <a id="ref-2"></a>Lee, D., Kim, S., Lee, S. “DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder.” *arXiv*, 2021. arXiv:[2107.07064](https://arxiv.org/abs/2107.07064). Prior; later version: Lee, Kim, Han, Lee, TOINet, IEEE SMC 2023, pp. 4441-4446, doi 10.1109/SMC53992.2023.10394004 (four authors). [wiki: arxiv-2107-07064-dal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107-07064-dal/article.md) [wiki: arxiv-2107.07064](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.07064/article.md)
3. <a id="ref-3"></a>Bras, C., Patel, T., Scharenborg, O. “Using articulated speech EEG signals for imagined speech decoding.” *Interspeech 2024*, 2024, 407-411. doi:[10.21437/Interspeech.2024-1289](https://doi.org/10.21437/Interspeech.2024-1289). Prior. [wiki: isca-bras24-articeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bras24-articeeg/article.md)
4. <a id="ref-4"></a>Duraisamy, S., Dubiel, M., Rekrut, M., Leiva, L. A. “Transfer Learning for Covert Speech Classification Using EEG Hilbert Envelope and Temporal Fine Structure.” *ICASSP 2025 - 2025 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025. doi:[10.1109/ICASSP49660.2025.10888880](https://doi.org/10.1109/ICASSP49660.2025.10888880). arXiv:[2502.04132](https://arxiv.org/abs/2502.04132). Concurrent; arXiv v1 2025-02. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transfer-learning-for-covert-speech-classification-using-eeg-hilbert-envelope-and-temporal-fine-) [wiki: arxiv-2502-04132-covtr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502-04132-covtr/article.md) [wiki: arxiv-2502.04132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.04132/article.md)
5. <a id="ref-5"></a>Sun, P., Qin, J. “Neural networks based EEG-Speech Models.” *arXiv*, 2016. arXiv:[1612.05369](https://arxiv.org/abs/1612.05369). Prior; counted by citation.
6. <a id="ref-6"></a>Rekrut, M., Selim, A. M., Krüger, A. “Improving Silent Speech BCI Training Procedures Through Transfer from Overt to Silent Speech.” *2022 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2022, 2650-2656. doi:[10.1109/SMC53654.2022.9945447](https://doi.org/10.1109/SMC53654.2022.9945447). Prior; cited by the target.
7. <a id="ref-7"></a>Alonso-Vázquez, D., Mendoza-Montoya, O., Caraza, R., Martinez, H. R., Antelis, J. M. “EEG-based classification of spoken words using machine learning approaches.” *Computation*, 2023, 11, 225. doi:[10.3390/computation11110225](https://doi.org/10.3390/computation11110225). Prior; same group, overt-only decoding of the same recordings.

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
- [`components/M03/overt-to-imagined-neural-transfer.csv`](../../components/M03/overt-to-imagined-neural-transfer.csv): M03 topic "overt-to-imagined-neural-transfer", every candidate paper with its decision (1526 slot-filled, 328 pattern match, usual design in 13, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Speech synthesis from intracranial stereotactic Electroencephalography using a neural vocoder

Arthur, Csapó · Infocommunications Journal 16(1), 47-55 · 2024 · [doi:10.36244/ICJ.2024.1.6](https://doi.org/10.36244/ICJ.2024.1.6)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt reading of single Dutch words (public dataset) | Overt reading or repetition |  | ● Standard |
| M02 Teacher signal | 80-band mel of the paired audio | Direct spectral regression from paired audio |  | ● Standard |
| M03 Train / calibrate | Per speaker, 80/20 train-test | Per-participant training |  | ✕ Not reported (Validation data undefined (§III-B, §III-D).) |
| M04 Use-time act | Overt speech, offline | Overt speech production |  | ● Standard |
| M05 Sensing | Clinical sEEG, 1024 Hz | Clinical ECoG or sEEG |  | ● Standard (One 127-channel input for all (§III-D).) |
| M06 Decoding | FC-DNN, 2D-CNN, 3D-CNN | Deep network regression, of 21 earlier | 10 of 21 | ● Standard (Earlier sEEG deep decoders exist; gain confounded with the vocoder.) |
| M07 Runtime aids | None | No language model |  | – Not applicable |
| M08 Output | Pretrained WaveGlow (NVIDIA checkpoint) | Neural vocoder, of 18 classified earlier | 6 of 18 | ● Standard (Same pretrained WaveGlow used earlier on sEEG; no crossed condition.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable |
| M10 Correction | Offline | Offline |  | – Not applicable |
| M11 Eval reference | Simultaneous audio, pitch-shifted | Recorded audio |  | ● Standard |
| M12 Evaluation | Per-speaker MCD; naturalness test, 9 listeners | Spectral metric against a chance reference; listener test |  | ✕ Not reported (No chance reference or intelligibility measure (§III, §IV).) |
| M13 Hardware & limits | Offline, clinical sEEG | Clinical monitoring, offline |  | ● Standard |

</details>

## Verdict

On the public Dutch sEEG word dataset the paper's [[1]](#ref-1) mean mel-cepstral distortion (MCD) of 4.55 dB had no published comparator, since the only earlier decoder on these data reported correlations alone [[2]](#ref-2); it is 16% below the authors' re-run of that linear baseline (5.39 dB), and the best later MCD, 3.92 dB [[3]](#ref-3) [later], comes from a table that mixes protocols, so today's gap of 0.63 dB has no matched split<!--calc-->. The paper swaps linear regression for neural networks (M06) and Griffin-Lim for a pretrained WaveGlow (M08); both are standard, as 10 of 21 earlier intracranial speech synthesizers used deep networks and 6 of 18 classifiable ones a neural vocoder (Appendix). One of them, an uncited sEEG decoder from the dataset authors' group, already ran the same pretrained WaveGlow [[4]](#ref-4), against the Introduction's claim that this combination "has not been previously explored" for sEEG. The headline comparison changes decoder and vocoder together (Table I), so neither the MCD gain nor the naturalness gain can be credited to the networks. Early stopping and learning-rate halving use a validation set that the 80/20 train-test split does not define (§III-B, §III-D), and the authors themselves call the output unintelligible, with naturalness of 18–29 of 100 (§IV-C).

## Against the field, component by component

### M06 Processing and decoding: feed-forward and convolutional regressors

**Usual approach:** Of 21 intracranial speech synthesizers first public before 2023-09, 10 regress acoustics with a deep network, 8 with a linear model and 3 select stored units (Appendix). On sEEG the dataset authors' group had run a CNN [[5]](#ref-5) and a recurrent decoder [[4]](#ref-4) beside linear ones [[6]](#ref-6), [[2]](#ref-2).

**State of the art:** The best later result on this dataset is a spectrogram correlation of 0.9349 from a WaveNet-style decoder (2026), scored on its validation portion with no held-out test set [[7]](#ref-7) [later]; no later study reports MCD on the target's split.

The networks do not separate (4.55, 4.78, 5.04 dB, Table I; §IV-C). The text says the FC-DNN "consistently produced the lowest MCD values across all speakers tested" (§IV-B), yet Table I gives the 3D-CNN 6.08 against 6.12 dB for sub-05 and the 2D-CNN 4.31 against 4.32 dB for sub-07. The earlier sEEG study, with five runs and the vocoder fixed, found its recurrent model ahead of a DenseNet in all three participants [[4]](#ref-4). Verdict: standard.

### M08 Output: pretrained WaveGlow instead of Griffin-Lim

**Usual approach:** Of the same 21 prior synthesizers, 6 use a neural vocoder, 4 Griffin-Lim, 3 unit concatenation, 3 parametric or formant synthesis and 2 no waveform; 3 cannot be classified (Appendix). Examples run from WaveNet on ECoG [[8]](#ref-8) to WaveGlow on sEEG [[4]](#ref-4); the dataset paper used Griffin-Lim [[2]](#ref-2).

**State of the art:** 4 of 6 [concurrent] intracranial synthesizers use a neural vocoder (Appendix). On this dataset the best later MCD is 3.92 dB for MiSTR (2025) [[3]](#ref-3) [later], in a table that reprints the target's 80/20 means (5.39, 5.04 dB) beside tenfold rows and omits its 4.55 dB.

The novelty sentence leans on the dataset paper, which wrote only that WaveGlow or WaveNet "may be applied to the current dataset" [[2]](#ref-2). On this dataset it is the first neural-vocoder output after 1 earlier decoder (Appendix), a first use on a public benchmark, not a new component. Table I has no crossed condition, so the vocoder's share is unmeasured. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt reading of single Dutch words (public dataset) | Overt reading or repetition | – | standard |
| M02 Training-only supervision | 80-band mel of the paired audio | Direct spectral regression from paired audio | – | standard |
| M03 Training and adaptation | Per speaker, 80/20 train-test | Per-participant training | – | not reported |
| M04 Use-time action | Overt speech, offline | Overt speech production | – | standard |
| M05 Sensors | Clinical sEEG, 1024 Hz | Clinical ECoG or sEEG | – | standard |
| M06 Processing and decoding | FC-DNN, 2D-CNN, 3D-CNN | Deep network regression, of 21 earlier (10) | – | standard |
| M07 Lexicon and LM | None | No language model | – | not applicable |
| M08 Output | Pretrained WaveGlow (NVIDIA checkpoint) | Neural vocoder, of 18 classified earlier (6) | [[3]](#ref-3) (2025): MCD 3.92 dB, same data, protocol not matched | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Simultaneous audio, pitch-shifted | Recorded audio | – | standard |
| M12 Evaluation | Per-speaker MCD; naturalness test, 9 listeners | Spectral metric against a chance reference; listener test | – | not reported |
| M13 Device and cost | Offline, clinical sEEG | Clinical monitoring, offline | – | standard |

## Where the claims outrun the evidence

- "Both the subjective listening tests and objective evaluations show that the neural network-based approaches outperformed the linear regression baseline" (§V): every network is paired with WaveGlow and the baseline with Griffin-Lim (Table I), and 9 non-Dutch listeners rated naturalness of 16 words (§IV-C), the property a vocoder changes most; there is no intelligibility measure or chance reference.
- The Discussion ("remained largely unexplored", §V) presents deep sEEG synthesis as new; two earlier sEEG deep decoders exist [[5]](#ref-5), [[4]](#ref-4).
- The paper follows the dataset paper to enable "direct comparison" (§I-A), but replaces its non-shuffled tenfold scheme [[2]](#ref-2) with one per-speaker 80/20 split (§III-B), so the 5.39 dB baseline is not the dataset paper's protocol.
- §IV-B says speakers with higher dataset-paper correlation "generally had lower MCD values"; §IV-C says MCD "does not highly correspond" to them.
- Hyperparameters were "selected through a series of preliminary experiments" with a validation set (§III-D), but the split defines only training and test portions (§III-B); if the test portion served, the networks were tuned on test data and the linear baseline was not.

## What the field needs next

- M08: linear and network decoders each run with Griffin-Lim and WaveGlow, plus WaveGlow resynthesis of the true spectrograms.
- M06: a recurrent encoder-decoder [[4]](#ref-4) on the public data, with a held-out validation portion and repeated runs.
- M12: word identification by Dutch listeners against chance, and MCD from vocoded audio on speech frames.

## Questions for the authors

- Was the 80/20 split made over word trials or frames, and which data drove early stopping and learning-rate halving?
- Was MCD computed from predicted spectrograms or vocoded audio, and with which alignment?
- Which corpus trained the WaveGlow checkpoint, and were the mel settings matched to it?
- How were participants with other than 127 channels handled (§III-D)?

## Appendix: literature search

Population for both topics: human decoders that reconstruct speech acoustics from intracranial recordings (ECoG, sEEG, intracortical arrays) during speech production, drawn from the 180-study keyword pool of the intracranial-synthesis topic tables plus the decoders the target cites; heard-speech reconstruction, text or phoneme decoders, classifiers, reviews, datasets without a decoder and scalp EEG excluded; versions merged; every candidate has an include or exclude decision in the topic files. Prior means first public before 2023-09; [concurrent] 2023-09 to 2024-09 (target first public 2024-03). Result: 21 prior studies (5 on sEEG, 1 on the public Dutch sEEG word dataset) and 6 [concurrent]; an ALS online-synthesis study counts as prior from its medRxiv posting (2023-07). Works the target cites outside the population: scalp EEG (Krishna 2020 and 2021; the authors' own 2022 EEG mel-spectral study), classification or representation learning (Brumberg 2011, Lesaja 2019 and 2022, BrainBERT), text decoding (Herff 2015) and an encoding study (Chartier 2018).

- M06, intracranial-synthesis-decoder-architecture (topic table, appended). Inclusion rule: the population above, classified by the regression model the study runs (deep network; linear, including Kalman and LDA on quantized bins; unit selection); a study running both linear and a shallow network counts as linear. Counts: 7,345 unique studies slot-filled for M06; 180 unique studies keyword matches. Prior designs: deep network 10 of 21, linear 8, unit selection 3; on sEEG, deep network 2 of 5 [[5]](#ref-5), [[4]](#ref-4); [concurrent] deep network 6 of 6 (keyword pool, designs labelled per study). Read: [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2); state of the art [[7]](#ref-7). Known-item recall 1.0 (4 of 4 target-cited decoders in the collection).
- M08, intracranial-synthesis-waveform-generation (topic table, appended). Inclusion rule: the same population, classified by the waveform step the study runs (pretrained neural vocoder; Griffin-Lim family; unit concatenation; parametric or formant synthesis; none). Counts: 3,268 unique studies slot-filled for M08; 180 unique studies keyword matches. Prior designs: neural vocoder 6 of 21 (18 classifiable), Griffin-Lim 4, unit concatenation 3, parametric or formant 3, none 2; on sEEG, neural vocoder 1 of 5 [[4]](#ref-4), Griffin-Lim 3; all 6 prior neural-vocoder studies pair it with a deep decoder; [concurrent] neural vocoder 4 of 6 (keyword pool, designs labelled per study). Read: [[4]](#ref-4), [[2]](#ref-2), [[8]](#ref-8); state of the art [[3]](#ref-3). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Arthur, F. V., Csapó, T. G. “Speech synthesis from intracranial stereotactic Electroencephalography using a neural vocoder.” *Infocommunications Journal*, 2024, 16(1), 47–55. doi:[10.36244/ICJ.2024.1.6](https://doi.org/10.36244/ICJ.2024.1.6). Target. Version of record, March 2024 issue. [wiki: doi-10.36244-icj.2024.1.6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.36244-icj.2024.1.6/article.md)
2. <a id="ref-2"></a>Verwoert, M., Ottenhoff, M. C., Goulis, S., Colon, A. J., Wagner, L., Tousseyn, S., et al. “Dataset of Speech Production in intracranial Electroencephalography.” *Scientific Data*, 2022, 9, 434. doi:[10.1038/s41597-022-01542-9](https://doi.org/10.1038/s41597-022-01542-9). Prior (bioRxiv 2022-04); the dataset used by the target, linear baseline with Griffin-Lim. [wiki: doi-10.1038-s41597-022-01542-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01542-9/article.md) [wiki: doi-10.1101-2022.04.05.487183](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.04.05.487183/article.md) [wiki: pmc-9307753-spproddata](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9307753-spproddata/article.md)
3. <a id="ref-3"></a>Al-Radhi, M. S., Németh, G., Gerazov, B. “MiSTR: Multi-Modal iEEG-to-Speech Synthesis with Transformer-Based Prosody Prediction and Neural Phase Reconstruction.” *Proc. Interspeech 2025*, 2025, 2930–2934. doi:[10.21437/Interspeech.2025-1334](https://doi.org/10.21437/Interspeech.2025-1334). arXiv:[2508.03166](https://arxiv.org/abs/2508.03166). Later; same dataset, tenfold cross-validation, MCD table. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mistr-multi-modal-ieeg-to-speech-synthesis-with-transformer-based-prosody-prediction-and-neural-phas) [wiki: arxiv-2508.03166](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.03166/article.md) [wiki: isca-alradhi25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-alradhi25_interspeech/article.md) [wiki: isca-alradhi25-mistr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-alradhi25-mistr/article.md)
4. <a id="ref-4"></a>Kohler, J., Ottenhoff, M. C., Goulis, S., Angrick, M., Colon, A. J., Wagner, L., et al. “Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework.” *Neurons, Behavior, Data analysis, and Theory*, 2022, 6(1). doi:[10.51628/001c.57524](https://doi.org/10.51628/001c.57524). arXiv:[2111.01457](https://arxiv.org/abs/2111.01457). Prior (arXiv 2021-11), same group as the dataset; sEEG recurrent encoder-decoder with pretrained WaveGlow; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthesizing-speech-from-intracranial-depth-electrodes-using-an-encoder-decoder-framework) [wiki: arxiv-2111.01457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01457/article.md)
5. <a id="ref-5"></a>Angrick, M., Ottenhoff, M., Goulis, S., Colon, A. J., Wagner, L., Krusienski, D. J., et al. “Speech Synthesis from Stereotactic EEG using an Electrode Shaft Dependent Multi-Input Convolutional Neural Network Approach.” *2021 43rd Annual International Conference of the IEEE Engineering in Medicine & Biology Society (EMBC)*, 2021, 6045–6048. doi:[10.1109/EMBC46164.2021.9629711](https://doi.org/10.1109/EMBC46164.2021.9629711). Prior; sEEG multi-input CNN with Griffin-Lim; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-stereotactic-eeg-using-an-electrode-shaft-dependent-multi-input-convolutional) [wiki: doi-10.1109-embc46164.2021.9629711](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-embc46164.2021.9629711/article.md)
6. <a id="ref-6"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Prior (bioRxiv 2020-12); sEEG linear decoder with Griffin-Lim; cited by the target as [23]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
7. <a id="ref-7"></a>Buragohain, R., Maheshwari, S., Nathwani, K. “Exploiting EEG-based Gamma-Band Time Frequency Feature in WaveNet Decoder Framework for High-Fidelity Speech Reconstruction.” *Proc. Interspeech 2026*, 2026, 4796–4800. doi:[10.21437/Interspeech.2026-377](https://doi.org/10.21437/Interspeech.2026-377). Later; same dataset, 80:20 split, spectrogram correlation only. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/exploiting-eeg-based-gamma-band-time-frequency-feature-in-wavenet-decoder-framework-for-high-fidelit) [wiki: isca-buragohain26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-buragohain26_interspeech/article.md)
8. <a id="ref-8"></a>Angrick, M., Herff, C., Mugler, E., Tate, M. C., Slutzky, M. W., Krusienski, D. J., et al. “Speech synthesis from ECoG using densely connected 3D convolutional neural networks.” *Journal of Neural Engineering*, 2019, 16(3), 036019. doi:[10.1088/1741-2552/ab0c59](https://doi.org/10.1088/1741-2552/ab0c59). Prior (bioRxiv 2018-11); ECoG DenseNet with a WaveNet vocoder. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-ecog-using-densely-connected-3d-convolutional-neural-networks) [wiki: doi-10.1088-1741-2552-ab0c59](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ab0c59/article.md) [wiki: pmc-6822609-3dcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6822609-3dcnn/article.md) [wiki: doi-10.1101-478644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-478644/article.md)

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
- [`components/M06/intracranial-synthesis-decoder-architecture.csv`](../../components/M06/intracranial-synthesis-decoder-architecture.csv): M06 topic "intracranial-synthesis-decoder-architecture", every candidate paper with its decision (7345 slot-filled, 180 pattern match, usual design in 79, 4 read in full)
- [`components/M08/intracranial-synthesis-waveform-generation.csv`](../../components/M08/intracranial-synthesis-waveform-generation.csv): M08 topic "intracranial-synthesis-waveform-generation", every candidate paper with its decision (3268 slot-filled, 180 pattern match, usual design in 51, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

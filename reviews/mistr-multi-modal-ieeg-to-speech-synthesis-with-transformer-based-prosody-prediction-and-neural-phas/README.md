# MiSTR: Multi-Modal iEEG-to-Speech Synthesis with Transformer-Based Prosody Prediction and Neural Phase Reconstruction

Mohammed Salah Al-Radhi, Géza Németh, Branislav Gerazov. Proc. Interspeech 2025, 2025. [doi:10.21437/Interspeech.2025-1334](https://doi.org/10.21437/Interspeech.2025-1334) · [arXiv:2508.03166](https://arxiv.org/abs/2508.03166)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt reading of Dutch words | Overt reading or repetition |  | ● Standard (Public dataset task.) |
| M02 Teacher signal | Mel regression from paired audio | Direct spectral regression |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | Tenfold CV; code normalizes on all frames | Training-fold normalization |  | ✕ Not reported (Text gives a 90/10 validation split with early stopping; released code uses all frames and a fixed 50 epochs.) |
| M04 Use-time act | Overt speech | Overt speech production |  | ● Standard (Taken from the dataset.) |
| M05 Sensing | Clinical sEEG, 1024 Hz | Clinical ECoG or sEEG |  | ● Standard (Electrode count not stated.) |
| M06 Decoding | Wavelet, coupling, audio-derived prosody; Transformer | High gamma, of 29 earlier | 20 of 29 | ▼ Behind (Audio-derived features enter test frames in the released code; the three earlier same-dataset decoders use neural input only; no ablation.) |
| M07 Runtime aids | None | No language model |  | ● Standard (Acoustic output only.) |
| M08 Output | IHPR (code: refined Griffin-Lim) | Neural vocoder, of 26 | 11 of 26 | ● Standard (Griffin-Lim family used by 6 of 26; no vocoder comparison on identical spectrograms.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Audio of 100 Dutch words | Recorded speech of the same trials |  | ● Standard (Described in the paper as continuous and isolated speech.) |
| M12 Evaluation | PC, MCD, STOI, HNR, MOSA-Net; no null | Null reference, of 22 | 18 of 22 | ▼ Behind (Two baseline MCDs come from an 80/20-split study; the Seq2Seq source reports no MCD.) |
| M13 Hardware & limits | Offline; public code | Offline laboratory study |  | ● Standard (No causal or real-time evaluation.) |

</details>

## Verdict

MiSTR's mean Mel-spectrogram correlation of 0.91 on the public Dutch sEEG word dataset [[1]](#ref-1) had no matched prior: the uncited NeuroIncept reported 0.9179 [[2]](#ref-2) and a later re-run of it 0.9050, both on 80/20 splits with neural-only input, while MiSTR used tenfold cross-validation with audio-derived inputs; a [later] decoder reports 0.9349 (80:20) [[3]](#ref-3). The released code, offered for reproduction, computes pitch, energy and the coupling term from each frame's own audio, test folds included, so as released the 0.91 is not a brain-only number and the features (M06) are behind the three earlier neural-only decoders on this dataset (Appendix). The phase step (M08) is standard: the released code is a refined Griffin-Lim loop, used by 6 of 26 classified earlier decoders (Appendix). The evaluation (M12) is behind: 18 of 22 classified earlier decoders score against a null (Appendix), MiSTR has none and no listener test, and two baseline MCDs equal another study's 80/20-split means [[4]](#ref-4). The dataset authors found their correlations mostly driven by speech versus silence [[5]](#ref-5), so correlation alone does not support the intelligibility claim.

## Against the field, component by component

### M06 Processing: wavelet, coupling and "prosodic" inputs

**Usual approach:** Of 29 earlier intracranial speech-synthesis decoders (Appendix), 20 feed high-gamma power, one extracted by Gabor wavelets [[6]](#ref-6); none of the 24 with a classified feature uses phase-amplitude coupling (Appendix). MiSTR adds wavelet energies, coupling and five "prosodic" features (§2.1).

**State of the art:** On this dataset, NeuroIncept reached mean PCC 0.9179 from high gamma, 80-20 split (2025) [[2]](#ref-2); a WaveNet decoder now reaches 0.9349, 80:20 split (2026) [[3]](#ref-3) [later]. Neither split matches MiSTR's tenfold protocol.

§2.1.3 defines energy as "the root mean square (RMS) of the neural signal" and §1 speaks of prosody "from speech-related neural activity"; in the released code, pitch (DIO, not the Harvest of §2.1.3), RMS energy, shimmer and the coupling term are computed on the participant's audio frames and concatenated with the iEEG features for every frame, test folds included (src/neural_signal_encoder.py:123–149, 228–232). Audio energy marks speech against silence, which drove the dataset authors' correlations [[5]](#ref-5). The three earlier decoders on this dataset use neural input only [[5]](#ref-5), [[4]](#ref-4), [[2]](#ref-2), a condition MiSTR does not meet. The Transformer sees sequences of length one (src/spectrogram_mapper_transformer.py:91), and no ablation isolates any input, so the 0.04 gain over the encoder-decoder baseline belongs to no component<!--calc-->. Verdict: behind the best comparable work, read in full [[2]](#ref-2).

### M08 Output: IHPR phase reconstruction

**Usual approach:** Of 26 earlier decoders with a classified waveform step (Appendix), 11 use a pretrained neural vocoder and 6 a Griffin-Lim inversion. MiSTR proposes harmonic-constrained iterative phase reconstruction (§2.3).

**State of the art:** On this dataset an FC-DNN with WaveGlow reached a mean MCD of 4.55 dB, per-speaker 80/20 split (2024) [[4]](#ref-4); MiSTR's 3.92 is lower but under another split, with audio-derived inputs, and MCD precedes the phase step.

The released reconstructor is a "refined Griffin-Lim algorithm" (src/harmonic_phase_reconstructor.py:78): ten iterations from a random phase offset, no f0 or harmonic weights, and the training script writes its audio through the dataset toolbox's Griffin-Lim, not IHPR (src/spectrogram_mapper_transformer.py:142). The HNR gain, 12.7 against 11.1 dB (+1.6 dB, 14%)<!--calc-->, compares full systems and does not isolate the phase step. Verdict: standard.

### M12 Evaluation: no null, mixed protocols

**Usual approach:** 18 of 22 earlier decoders with a classified evaluation score against a chance, shuffled or circular-shift null (Appendix), including the dataset paper with 1000 circular shifts [[5]](#ref-5). MiSTR gives none (§4, Table 1).

**State of the art:** On this dataset, Arthur and Csapó's listening test gave naturalness of 18–29 out of 100 (2024) [[4]](#ref-4); NeuroIncept and the 2026 decoder ran none [[2]](#ref-2), [[3]](#ref-3).

Table 1's regression (5.39) and 3D-CNN (5.04) MCDs are the means of [[4]](#ref-4), from an 80/20 split, though §3.3 claims "the same 10-fold cross-validation setup". The Seq2Seq row is credited to Duraivel et al., a phoneme decoder that reports no MCD [[7]](#ref-7). The code fits z-scores and the autoencoder on all frames before the folds and trains 50 fixed epochs (src/spectrogram_mapper_transformer.py:87, 175–188), unlike §3.2. Verdict: behind; best comparable work read [[5]](#ref-5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt reading of Dutch words | Overt reading or repetition | – | standard |
| M02 Training-only supervision | Mel regression from paired audio | Direct spectral regression | – | standard |
| M03 Training and adaptation | Tenfold CV; code normalizes on all frames | Training-fold normalization | – | not reported |
| M04 Use-time action | Overt speech | Overt speech production | – | standard |
| M05 Sensors | Clinical sEEG, 1024 Hz | Clinical ECoG or sEEG | – | standard |
| M06 Processing and decoding | Wavelet, coupling, audio-derived prosody; Transformer | High gamma, of 29 earlier (20) | – | behind |
| M07 Lexicon and LM | None | No language model | – | standard |
| M08 Output | IHPR (code: refined Griffin-Lim) | Neural vocoder, of 26 (11) | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Audio of 100 Dutch words | Recorded speech of the same trials | – | standard |
| M12 Evaluation | PC, MCD, STOI, HNR, MOSA-Net; no null | Null reference, of 22 (18) | – | behind |
| M13 Device and cost | Offline; public code | Offline laboratory study | – | standard |

## Where the claims outrun the evidence

- "State-of-the-art speech intelligibility" (Abstract) has no listener measure and no matched comparison with 0.9179 [[2]](#ref-2).
- §2.1.3 computes energy from "the neural signal"; the code computes it, pitch and coupling from the audio, test frames included (src/neural_signal_encoder.py:123–149, 228–232).
- "Outperforms all baselines across all evaluation metrics" (§4) conflicts with Table 1's MCD (3.92 against 3.90), as the authors note.
- §3.1 says "continuous and isolated speech"; the dataset holds 100 single words per participant [[5]](#ref-5).

## What the field needs next

- M06: rerun with iEEG-only inputs and fold-internal normalization, and report the change from 0.91.
- M08: IHPR against WaveGlow on identical spectrograms [[4]](#ref-4).
- M12: circular-shift chance [[5]](#ref-5) and listener identification.

## Questions for the authors

- Did the Table 1 runs use audio-derived prosody features at test time?
- Which baseline rows were re-run, and where do the Seq2Seq values come from?
- Which reconstructor produced the Table 1 audio, IHPR or Griffin-Lim?

## Appendix: literature search

Population for all three topics: human decoders that reconstruct speech acoustics from intracranial recordings (ECoG, sEEG or depth electrodes, intracortical arrays) during overt, attempted, mimed or imagined speech; heard-speech reconstruction, text or phoneme decoders, classifiers, reviews, datasets without a synthesis decoder, scalp EEG/MEG and non-neural sensors excluded; versions merged. Candidates: the keyword pool of the existing topic tables (pattern match, 180 unique studies over 7,345 slot-filled unique studies), every work in the target's reference list and same-dataset decoders, each with an include or exclude decision. Prior = first public before 2025-02: 29 unique decoders; designs labelled per study from method passages, unclassified where the passage is not in the collection or not explicit. Same-dataset prior decoders: 3 (Verwoert 2022, Arthur and Csapó 2024, NeuroIncept 2025). Known-item recall 1.0 for each topic (5 of 5 target-cited intracranial synthesis decoders in the collection).

- M06 intracranial-synthesis-neural-features. Inclusion rule: prior decoders classified by the neural feature fed to the acoustic decoder; wavelet-derived and phase-amplitude-coupling inputs flagged. Counts: high-gamma power or envelope 20 of 29 (24 classified, 5 unclassified); intracortical spike-based 3; multiband power 1; wavelet-derived high gamma 1; phase-amplitude coupling input 0; same-dataset decoders with neural-only input 3 of 3. Transformer decoders among the 29: 5. Known-item recall 1.0. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5), [[4]](#ref-4), [[6]](#ref-6), target with code.
- M08 intracranial-synthesis-waveform-generation. Inclusion rule: the same population classified by waveform generation. Counts over 26 classified (3 unclassified): neural vocoder 11, Griffin-Lim family 6, unit concatenation 3, parametric or formant vocoder 3, no waveform 3. Known-item recall 1.0. Read in full: [[4]](#ref-4), [[5]](#ref-5), target with code.
- M12 neural-speech-synthesis-null-reference. Inclusion rule: the same population classified by whether reconstruction or identification is scored against a chance, shuffled or circular-shift null. Keyword pool of this table: pattern match, 179 unique studies. Counts over 22 classified (7 unclassified): null reference 18, none 4. Known-item recall 1.0. Read in full: [[5]](#ref-5), [[7]](#ref-7), target.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Al-Radhi, M. S., Németh, G., Gerazov, B. “MiSTR: Multi-Modal iEEG-to-Speech Synthesis with Transformer-Based Prosody Prediction and Neural Phase Reconstruction.” *Proc. Interspeech 2025*, 2025, 2930–2934. doi:[10.21437/Interspeech.2025-1334](https://doi.org/10.21437/Interspeech.2025-1334). arXiv:[2508.03166](https://arxiv.org/abs/2508.03166). Target. Read as arXiv 2508.03166v1 with the public code (commit e389793). [wiki: arxiv-2508.03166](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.03166/article.md) [wiki: isca-alradhi25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-alradhi25_interspeech/article.md) [wiki: isca-alradhi25-mistr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-alradhi25-mistr/article.md)
2. <a id="ref-2"></a>Khanday, O. M., Pérez-Córdoba, J. L., Mir, M. Y., Najar, A. A., Gonzalez-Lopez, J. A. “NeuroIncept Decoder for High-Fidelity Speech Reconstruction from Neural Activity.” *Proc. IEEE ICASSP 2025*, 2025. doi:[10.1109/ICASSP49660.2025.10888547](https://doi.org/10.1109/ICASSP49660.2025.10888547). arXiv:[2501.03757](https://arxiv.org/abs/2501.03757).
3. <a id="ref-3"></a>Buragohain, R., Maheshwari, S., Nathwani, K. “Exploiting EEG-based Gamma-Band Time Frequency Feature in WaveNet Decoder Framework for High-Fidelity Speech Reconstruction.” *Proc. Interspeech 2026*, 2026, 4796–4800. doi:[10.21437/Interspeech.2026-377](https://doi.org/10.21437/Interspeech.2026-377). [later] [wiki: isca-buragohain26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-buragohain26_interspeech/article.md)
4. <a id="ref-4"></a>Arthur, F. V., Csapó, T. G. “Speech synthesis from intracranial stereotactic Electroencephalography using a neural vocoder.” *Infocommunications Journal*, 2024, 16(1), 47–55. doi:[10.36244/ICJ.2024.1.6](https://doi.org/10.36244/ICJ.2024.1.6). [wiki: doi-10.36244-icj.2024.1.6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.36244-icj.2024.1.6/article.md)
5. <a id="ref-5"></a>Verwoert, M., Ottenhoff, M. C., Goulis, S., Colon, A. J., Wagner, L., Tousseyn, S., et al. “Dataset of Speech Production in intracranial Electroencephalography.” *Scientific Data*, 2022, 9, 434. doi:[10.1038/s41597-022-01542-9](https://doi.org/10.1038/s41597-022-01542-9). [wiki: doi-10.1038-s41597-022-01542-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01542-9/article.md) [wiki: doi-10.1101-2022.04.05.487183](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.04.05.487183/article.md) [wiki: pmc-9307753-spproddata](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9307753-spproddata/article.md)
6. <a id="ref-6"></a>Berezutskaya, J., Freudenburg, Z. V., Vansteensel, M. J., Aarnoutse, E. J., Ramsey, N. F., van Gerven, M. A. J. “Direct speech reconstruction from sensorimotor brain activity with optimized deep learning models.” *Journal of Neural Engineering*, 2023, 20(5), 056010. doi:[10.1088/1741-2552/ace8be](https://doi.org/10.1088/1741-2552/ace8be). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/direct-speech-reconstruction-from-sensorimotor-brain-activity-with-optimized-deep-learning) [wiki: doi-10.1088-1741-2552-ace8be](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ace8be/article.md)
7. <a id="ref-7"></a>Duraivel, S., Rahimpour, S., Chiang, C., Trumpis, M., Wang, C., Barth, K., et al. “High-resolution neural recordings improve the accuracy of speech decoding.” *Nature Communications*, 2023, 14, 6938. doi:[10.1038/s41467-023-42555-1](https://doi.org/10.1038/s41467-023-42555-1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-resolution-neural-recordings-improve-the-accuracy-of-speech-decoding) [wiki: doi-10.1038-s41467-023-42555-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-023-42555-1/article.md)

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
- [`components/M06/intracranial-synthesis-neural-features.csv`](../../components/M06/intracranial-synthesis-neural-features.csv): M06 topic "intracranial-synthesis-neural-features", every candidate paper with its decision (7345 slot-filled, 180 pattern match, usual design in 62, 3 read in full)
- [`components/M08/intracranial-synthesis-waveform-generation.csv`](../../components/M08/intracranial-synthesis-waveform-generation.csv): M08 topic "intracranial-synthesis-waveform-generation", every candidate paper with its decision (3268 slot-filled, 180 pattern match, usual design in 51, 2 read in full)
- [`components/M12/neural-speech-synthesis-null-reference.csv`](../../components/M12/neural-speech-synthesis-null-reference.csv): M12 topic "neural-speech-synthesis-null-reference", every candidate paper with its decision (6960 slot-filled, 179 pattern match, usual design in 9, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

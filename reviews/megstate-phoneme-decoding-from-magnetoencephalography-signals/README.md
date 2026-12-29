# MEGState: Phoneme Decoding from Magnetoencephalography Signals

Shuntaro Suzuki, Chia-Chun Dan Hsu, Yu Tsao, Komei Sugiura. LibriBrain Competition 2025 at NeurIPS 2025; arXiv preprint, December 2025. [arXiv:2512.17978](https://arxiv.org/abs/2512.17978)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive listening to audiobook narration | Listening to natural speech (dataset protocol) |  | ● Standard (Unchanged from LibriBrain.) |
| M02 Teacher signal | 39 ARPAbet phoneme labels aligned to the audio | Phoneme labels from forced alignment |  | ● Standard (Unchanged from LibriBrain.) |
| M03 Train / calibrate | Uniform two-label draw, 100-window class averages, mixup at alpha 0.5 | Same-phoneme averaging in training and test (dataset protocol); mixup in an earlier EEG-to-mel decoder |  | ● Standard (No row without the sampler; almost every training input blends two classes.) |
| M04 Use-time act | Test-time averaging depth not stated | 100-window averages on the competition holdout; single windows reported separately |  | ✕ Not reported (Test counts are single windows, but test accuracy implies averaging of unstated depth.) |
| M05 Sensing | 306-sensor MEG, 0.1-125 Hz, 250 Hz | Whole-head MEG at the dataset's preprocessing |  | ● Standard (Unchanged from LibriBrain.) |
| M06 Decoding | Four-kernel convolution, two S5 blocks per sensor | Convolutional decoder; state-space layers in 2 earlier listened-speech EEG decoders, none on MEG or per sensor | 2 of 2 | ● Standard (Single-model scores similar to a Conformer's (55.74% vs 55.09%, set not stated).) |
| M07 Runtime aids | None | No lexicon or language model for isolated phoneme classes |  | – Not applicable (Isolated-window classification.) |
| M08 Output | One of 39 phonemes per window | Closed-set phoneme class |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | None in offline studies |  | – Not applicable (Offline study.) |
| M10 Correction | None | None in offline studies |  | – Not applicable (Offline study.) |
| M11 Eval reference | Dataset phoneme alignment | Forced alignment supplied with the corpus |  | ● Standard (Taken from LibriBrain.) |
| M12 Evaluation | Five seeds, mean and SD; p<0.05 with unnamed test | Seeds with spread; organisers' holdout |  | ● Standard (Baseline row has no stated conditions; reported reference-baseline figures range 6.10-60.39%; ablation gap inside seed spread.) |
| M13 Hardware & limits | Offline, one participant | Offline laboratory MEG |  | ● Standard (No device or online use.) |

</details>

## Verdict

On LibriBrain 2025 phoneme classification (39 classes, 100-window averages, macro-F1), MEGState's five-model ensemble scored 68.41% and a single model 55.74% on the public leaderboard (Sec. 4) [[1]](#ref-1); no result on this task predates the dataset's June 2025 release, and on the independent final holdout the team placed second at 73%, 0.6 points behind MEGConformer's 73.6% [[2]](#ref-2) [later] [[3]](#ref-3) [concurrent], still the best result. The decoder (M06) is standard: 2 earlier neural speech decoders used state-space layers [[4]](#ref-4) [[5]](#ref-5) (Appendix). The training sampler (M03) is standard and not ablated (Table 1). Test averaging (M04) is unstated, so no Table 1 figure compares with other work, and the baseline's training conditions are unstated too. Removing the state-space block costs 3.93 macro-F1 points, inside the ablated model's 4.44-point seed spread (Table 1), so "both modules contribute substantially" (Sec. 4) is unshown for it<!--calc-->.

## Against the field, component by component

### M06 Decoder: multi-resolution convolution and per-sensor S5 blocks

**Usual approach:** The LibriBrain reference decoder is "a lightweight convolutional neural" network [[6]](#ref-6). Deep state-space layers appear in 2 earlier neural speech decoders, both reconstructing heard speech from EEG [[4]](#ref-4) [[5]](#ref-5); 0 of the 2 use MEG, run the layer per sensor or classify phoneme windows (Appendix). POSSM [concurrent] compares S4D and Mamba backbones for intracortical phoneme sequences [[7]](#ref-7). MEGState adds two S5 blocks per sensor after a multi-kernel convolution (Sec. 2.2, 3.2).

**State of the art:** MEGConformer (2025) [concurrent], 73.6% macro-F1 on the final holdout [[3]](#ref-3), against MEGState's 73% there [[2]](#ref-2).

The organisers say the two leaders "converged on similar approaches" [[2]](#ref-2) [later]. MEGConformer's single models score 55.09 ± 1.77% on a set it does not name [[3]](#ref-3), similar to MEGState's 55.74% on the public leaderboard (Table 1). MEBM-Phoneme [concurrent] adds multi-scale convolution on the same track [[8]](#ref-8). Per-sensor S5 on MEG is new but untested against a non-state-space decoder with the same sampler. Standard.

### M03 Training: class-balanced prototype averaging with mixup

**Usual approach:** The LibriBrain authors average same-phoneme windows "both during model training and evaluation" [[6]](#ref-6); mixup of neural windows appears in an earlier EEG-to-mel decoder [[9]](#ref-9). MEGState mixes two 100-window prototypes of uniform label draws at 0.5 (Sec. 3.2).

**State of the art:** MEGConformer (2025) [concurrent] trains on 100-sample groups reshuffled every epoch [[3]](#ref-3).

At a fixed 0.5, nearly every training input blends two classes (pure only about 1 time in 39), while each test input has one class<!--calc-->. Table 1 ablates only network modules, so the architecture's 6.29-point gain (Sec. 4) lacks a baseline trained on the same inputs. Standard.

### M04 Test input: averaged or single windows

**Usual approach:** LibriBrain reports 3.99% balanced accuracy on single windows and above 60% with 100 averaged windows [[6]](#ref-6); the competition holdout uses 100-window averages [[10]](#ref-10).

**State of the art:** MEGConformer (2025) [concurrent], 73.6% macro-F1 on the final holdout [[3]](#ref-3).

The split counts give about 8 samples per second of the 52.32 hours<!--calc-->, so the 12,051 test samples (Sec. 3.1) are single windows; yet the 45.53% balanced accuracy (Sec. 4), about eleven times the single-window figure, implies test averaging of unstated depth<!--calc-->. Not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening to audiobook narration | Listening to natural speech (dataset protocol) | – | standard |
| M02 Training-only supervision | 39 ARPAbet phoneme labels aligned to the audio | Phoneme labels from forced alignment | – | standard |
| M03 Training and adaptation | Uniform two-label draw, 100-window class averages, mixup at alpha 0.5 | Same-phoneme averaging in training and test (dataset protocol); mixup in an earlier EEG-to-mel decoder | – | standard |
| M04 Use-time action | Test-time averaging depth not stated | 100-window averages on the competition holdout; single windows reported separately | 73.6% macro-F1 on the final 100-window holdout [[3]](#ref-3) [concurrent] | not reported |
| M05 Sensors | 306-sensor MEG, 0.1-125 Hz, 250 Hz | Whole-head MEG at the dataset's preprocessing | – | standard |
| M06 Processing and decoding | Four-kernel convolution, two S5 blocks per sensor | Convolutional decoder; state-space layers in 2 earlier listened-speech EEG decoders, none on MEG or per sensor (2) | Conformer, 73.6% final-holdout macro-F1 against MEGState's 73% [[3]](#ref-3) [[2]](#ref-2) [concurrent] | standard |
| M07 Lexicon and LM | None | No lexicon or language model for isolated phoneme classes | – | not applicable |
| M08 Output | One of 39 phonemes per window | Closed-set phoneme class | – | standard |
| M09 Confirmation | None | None in offline studies | – | not applicable |
| M10 Correction | None | None in offline studies | – | not applicable |
| M11 Reference construction | Dataset phoneme alignment | Forced alignment supplied with the corpus | – | standard |
| M12 Evaluation | Five seeds, mean and SD; p<0.05 with unnamed test | Seeds with spread; organisers' holdout | – | standard |
| M13 Device and cost | Offline, one participant | Offline laboratory MEG | – | standard |

## Where the claims outrun the evidence

- The baseline row (34.82% macro-F1 on the test split, Table 1) has no stated training or averaging conditions. Reported reference-baseline figures range from 6.10% [[3]](#ref-3) through 44% on the final holdout [[2]](#ref-2) to 60.39%, split unstated [[10]](#ref-10).
- Without the convolution module, kappa falls to 37.90% against the baseline's 45.71%, with a significance dagger, while accuracy rises to 40.25% from 38.80% (Table 1); the text is silent on it.
- "Consistently surpasses baseline model" (Abstract) holds on the test split only; the leaderboard column has no baseline (Table 1), and MEGState improves on 19 of 39 phonemes (Sec. 4).
- The leaderboard ensemble (Sec. 4) adds 12.67 points over a single model<!--calc-->, close to the organisers' cross-team estimate of about 13 for voting [[2]](#ref-2), and about twice the test-split gain credited to the architecture.
- Sec. 1 cites the motor-imagery Cortical-SSM [[11]](#ref-11) for "continuous speech reconstruction from intracranial recordings".

## What the field needs next

- M04: test scores at stated averaging depths (1, 10, 100 windows).
- M03: baseline and Conformer retrained with the prototype sampler, MEGState without it.
- M06: per-sensor against shared-sensor S5 and a Conformer at matched size, ten seeds each.

## Questions for the authors

- Are test samples averaged, and over how many windows?
- Was the baseline trained with the same sampler, epochs and inputs?
- The organisers credit the top two teams with class-weighted losses; did the final submission use loss weighting beyond Sec. 3.2?
- Which test gives p<0.05, over seeds, samples or phonemes?

## Appendix: literature search

Window: prior = first public before June 2025; [concurrent] June 2025 to June 2026; [later] after, by month (target first public 19 December 2025, arXiv:2512.17978v1). Candidates merged by title; every candidate given an include or exclude decision; the target's references screened by the same rules.

- M06, neural-signal-state-space-model-decoder. Inclusion rule: speech or language decoders from EEG, MEG, ECoG, sEEG or intracortical recordings whose decoder applies deep state-space layers (S4, S5, Mamba or another structured or selective state-space layer) to the neural signal; classical state-space models, layers applied only to audio, attention detection, studies that only cite such a model, and participant or electrode labels such as S4 are excluded. Slot-filled 7,345 unique studies; keyword matches 90 unique studies in study records plus 179 records from a source-text search of the whole collection; 281 records screened, 11 unique studies included. Prior unique studies 2: listened-speech EEG decoders 2 of 2 [[4]](#ref-4) [[5]](#ref-5); per-sensor state-space layers 0 of 2; MEG input 0 of 2; phoneme classification 0 of 2. [concurrent] 2 besides the target, one of them an intracortical phoneme-sequence decoder comparing S4D and Mamba [[7]](#ref-7); [later] 6. The group's Cortical-SSM [[11]](#ref-11) is a motor-imagery decoder and falls outside the rule. Papers read: [[4]](#ref-4), [[5]](#ref-5), [[7]](#ref-7), [[3]](#ref-3), target. Known-item recall 1.0 (3 seeds chosen outside the screening step).
- M03, neural-signal-training-augmentation (topic table appended). Inclusion rule: speech or language decoders from EEG, MEG, ECoG, sEEG or intracortical recordings that perturb or remix real training recordings (noise, shifts and crops, masking, scaling, mixup, injected artifact signals); generated signals, target-only augmentation and artifact removal excluded. Slot-filled 1,526 unique studies; keyword matches 45 unique studies. Mixup mentions over the whole collection: 23 records naming mixup in the main text of neural-signal studies, of which one earlier speech decoder trains with it [[9]](#ref-9) and none mixes class-averaged prototypes; same-phoneme averaging in training and test in the dataset paper [[6]](#ref-6) [concurrent]. [concurrent] mixup users 4. No design count against the augmentation population is given. Papers read: [[9]](#ref-9), [[6]](#ref-6), [[3]](#ref-3). Known-item recall 1.0.
- M04 and M12: compared within the LibriBrain protocol [[6]](#ref-6) [[10]](#ref-10), the organisers' final report [[2]](#ref-2) and the concurrent entries [[3]](#ref-3) [[8]](#ref-8); MEBM-Phoneme reports a peak accuracy (not macro-F1) of up to 72% on the first half of the online test set. MEGConformer's first version reports 65.83% on the preliminary public leaderboard, with an unnamed leader at 73.82%.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Suzuki, S., Hsu, C. D., Tsao, Y., Sugiura, K. “MEGState: Phoneme Decoding from Magnetoencephalography Signals.” *LibriBrain Competition 2025 at the 39th Conference on Neural Information Processing Systems (NeurIPS 2025); arXiv preprint*, 2025. arXiv:[2512.17978](https://arxiv.org/abs/2512.17978). Target. Fixed version arXiv:2512.17978v1 (19 Dec 2025, 5 pages). [wiki: arxiv-2512.17978](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.17978/article.md)
2. <a id="ref-2"></a>Elvers, G., Landau, G., Mantegna, F., Özdogan, M., Kim, T., Kwon, T., et al. “Benchmarking Non-Invasive Speech BCIs: Lessons Learned from the 2025 PNPL Competition.” *Proceedings of the NeurIPS 2025 Competition Track, PMLR 276*, 2026, 69-89. <https://proceedings.mlr.press/v276/elvers26a.html> Lists BrainWatson (this paper) second in the final phoneme ranking. [later]
3. <a id="ref-3"></a>de Zuazo, X., Saratxaga, I., Navas, E. “MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification.” *Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026. doi:[10.21437/odyssey.2026-18](https://doi.org/10.21437/odyssey.2026-18). arXiv:[2512.01443](https://arxiv.org/abs/2512.01443). First public as arXiv:2512.01443 (December 2025). [concurrent] [wiki: isca-zuazo26-megconf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zuazo26-megconf/article.md)
4. <a id="ref-4"></a>Lee, J., Kommineni, A., Feng, T., Avramidis, K., Shi, X., Kadiri, S. R., et al. “Toward Fully-End-to-End Listened Speech Decoding from EEG Signals.” *Interspeech*, 2024. doi:[10.21437/Interspeech.2024-223](https://doi.org/10.21437/Interspeech.2024-223). arXiv:[2406.08644](https://arxiv.org/abs/2406.08644). Fixed version arXiv:2406.08644v1 (12 Jun 2024). [wiki: arxiv-2406.08644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.08644/article.md) [wiki: isca-lee24c-e2eeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c-e2eeeg/article.md) [wiki: isca-lee24c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c_interspeech/article.md)
5. <a id="ref-5"></a>Fan, C., Zhang, S., Zhang, J., Pan, Z., Lv, Z. “SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG.” *arXiv preprint*, 2025. arXiv:[2501.10402](https://arxiv.org/abs/2501.10402). Fixed version arXiv:2501.10402v1 (3 Jan 2025). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ssm2mel-state-space-model-to-reconstruct-mel-spectrogram-from-the-eeg) [wiki: arxiv-2501.10402](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.10402/article.md) [wiki: arxiv-2501-10402-ssm2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501-10402-ssm2mel/article.md)
6. <a id="ref-6"></a>Özdogan, M., Landau, G., Elvers, G., Jayalath, D., Somaiya, P., Mantegna, F., et al. “LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale.” *NeurIPS Datasets and Benchmarks Track; arXiv preprint*, 2025. arXiv:[2506.02098](https://arxiv.org/abs/2506.02098). Fixed version arXiv:2506.02098v1 (2 Jun 2025). [concurrent] [wiki: arxiv-2506.02098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02098/article.md)
7. <a id="ref-7"></a>Ryoo, A. H., Krishna, N. H., Mao, X., Azabou, M., Dyer, E. L., Perich, M. G., et al. “Generalizable, Real-Time Neural Decoding with Hybrid State-Space Models.” *NeurIPS 2025; arXiv preprint*, 2025. arXiv:[2506.05320](https://arxiv.org/abs/2506.05320). First public as arXiv:2506.05320v1 (5 Jun 2025). [concurrent] [wiki: arxiv-2506.05320](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.05320/article.md)
8. <a id="ref-8"></a>Liang, J., Zhang, Z., Li, S., Zheng, L. “MEBM-Phoneme: Multi-scale Enhanced BrainMagic for End-to-End MEG Phoneme Classification.” *arXiv preprint*, 2026. arXiv:[2603.02254](https://arxiv.org/abs/2603.02254). Fixed version arXiv:2603.02254v1 (27 Feb 2026). [concurrent] [wiki: arxiv-2603.02254](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.02254/article.md)
9. <a id="ref-9"></a>Li, H., Fang, Y., Zhang, X., Chen, F., Gao, G. “Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction.” *Interspeech*, 2024. doi:[10.21437/Interspeech.2024-1662](https://doi.org/10.21437/Interspeech.2024-1662). [wiki: isca-li24ga-eeg2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24ga-eeg2mel/article.md) [wiki: isca-li24ga_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24ga_interspeech/article.md)
10. <a id="ref-10"></a>Landau, G., Özdogan, M., Elvers, G., Mantegna, F., Somaiya, P., Jayalath, D., et al. “The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset.” *NeurIPS Competition Track; arXiv preprint*, 2025. arXiv:[2506.10165](https://arxiv.org/abs/2506.10165). Fixed version arXiv:2506.10165v1 (11 Jun 2025). [concurrent] [wiki: arxiv-2506.10165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.10165/article.md)
11. <a id="ref-11"></a>Suzuki, S., Nagashima, S., Hirata, M., Sugiura, K. “Cortical-SSM: A Deep State Space Model for EEG and ECoG Motor Imagery Decoding.” *arXiv preprint*, 2025. arXiv:[2510.15371](https://arxiv.org/abs/2510.15371). Cited by the target; first public 17 Oct 2025. [concurrent]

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
- [`components/M03/neural-signal-training-augmentation.csv`](../../components/M03/neural-signal-training-augmentation.csv): M03 topic "neural-signal-training-augmentation", every candidate paper with its decision (1526 slot-filled, 45 pattern match, usual design in 12, 2 read in full)
- [`components/M06/neural-signal-state-space-model-decoder.csv`](../../components/M06/neural-signal-state-space-model-decoder.csv): M06 topic "neural-signal-state-space-model-decoder", every candidate paper with its decision (7345 slot-filled, 90 pattern match, usual design in 2, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

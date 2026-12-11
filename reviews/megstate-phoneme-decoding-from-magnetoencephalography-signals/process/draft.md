# MEGState: Phoneme Decoding from Magnetoencephalography Signals

Shuntaro Suzuki, Chia-Chun Dan Hsu, Yu Tsao, Komei Sugiura. LibriBrain Competition 2025 at NeurIPS 2025; arXiv preprint, December 2025. [arXiv:2512.17978](https://arxiv.org/abs/2512.17978)

## Verdict

On the LibriBrain 2025 phoneme holdout (39 classes, 100-window averages, macro-F1), MEGState scored 68.41% with a five-model ensemble and 55.74% as a single model (Sec. 4) [[1]](#ref-1); no result on this task predates the dataset's June 2025 release, the organisers' reference reached 60.39% [[2]](#ref-2) [concurrent], and the track winner, MEGConformer [concurrent], reached 73.6% with five-seed voting and 55.09 ± 1.77% per model [[3]](#ref-3), still the best on this holdout (Appendix). The decoder (M06) is standard: state-space layers had already entered speech decoding from neural recordings in 2 earlier listened-speech EEG decoders [[4]](#ref-4) [[5]](#ref-5) (Appendix), and single-model holdout scores do not separate per-sensor S5 blocks from a Conformer. The training sampler (M03) is standard and not ablated (Table 1). The test protocol (M04) is the weakest point: test averaging is unstated, so the 6.29-point gain (Sec. 4) rests on a baseline of unknown strength. Removing the state-space block costs 3.93 macro-F1 points, inside the ablated model's 4.44-point seed spread (Table 1), so "both modules contribute substantially" (Sec. 4) is unshown for it<!--calc-->.

## Against the field, component by component

### M06 Decoder: multi-resolution convolution and per-sensor S5 blocks

**Usual approach:** The LibriBrain reference decoder is "a lightweight convolutional neural" network [[6]](#ref-6). Deep state-space layers appear in 2 earlier neural speech decoders, both reconstructing heard speech from EEG [[4]](#ref-4) [[5]](#ref-5); 0 of the 2 use MEG, run the layer per sensor or classify phonemes (Appendix). MEGState adds two S5 blocks per sensor after a multi-kernel convolution (Sec. 2.2, 3.2).

**State of the art:** MEGConformer (2025) [concurrent], 73.6% holdout macro-F1 by five-seed vote and 55.09 ± 1.77% per model [[3]](#ref-3), against MEGState's 68.41% and 55.74% (Table 1).

Single models differ by 0.65 points, inside MEGConformer's seed spread<!--calc-->. Both headline figures are five-model votes, and the 5.19-point gap opens only after voting<!--calc-->. MEBM-Phoneme [concurrent] adds multi-scale convolution on the same track [[7]](#ref-7); the state-space design follows the group's Cortical-SSM for motor imagery [[8]](#ref-8) [concurrent]. Per-sensor S5 on MEG phonemes is new, but untested against a non-state-space decoder trained with the same sampler. Standard.

### M03 Training: class-balanced prototype averaging with mixup

**Usual approach:** The LibriBrain authors average same-phoneme windows "both during model training and evaluation" [[6]](#ref-6); mixup of neural training windows appears in 1 earlier speech decoder [[9]](#ref-9) (Appendix). MEGState mixes two 100-window prototypes of uniformly drawn labels at a fixed 0.5 (Sec. 3.2).

**State of the art:** MEGConformer (2025) [concurrent] trains on 100-sample groups reshuffled every epoch and holds the best holdout score [[3]](#ref-3).

At a fixed 0.5, nearly every training input blends two classes (pure only about 1 time in 39), while each test input has one class<!--calc-->. Table 1 ablates only network modules, so the architecture's 6.29-point gain (Sec. 4) lacks a baseline trained on the same inputs. Standard.

### M04 Test input: averaged or single windows

**Usual approach:** LibriBrain reports 3.99% balanced accuracy on single windows and above 60% with 100 averaged windows [[6]](#ref-6); the competition holdout uses 100-window averages [[2]](#ref-2).

**State of the art:** MEGConformer (2025) [concurrent], 73.6% macro-F1 on 100-window averages [[3]](#ref-3).

The paper gives 12,051 test samples (Sec. 3.1) but no averaging depth; its 45.53% balanced accuracy (Sec. 4), about eleven times the single-window figure, implies averaging whose depth decides every number in Table 1<!--calc-->. Not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening to audiobook narration | Listening to natural speech (dataset protocol) | – | standard |
| M02 Training-only supervision | 39 ARPAbet phoneme labels aligned to the audio | Phoneme labels from forced alignment | – | standard |
| M03 Training and adaptation | Uniform two-label draw, 100-window class averages, mixup at alpha 0.5 | Same-phoneme averaging in training and test; mixup in 1 earlier neural speech decoder (1) | 100-sample groups reshuffled each epoch, 73.6% holdout macro-F1 [[3]](#ref-3) [concurrent] | standard |
| M04 Use-time action | Test-time averaging depth not stated | 100-window averages on the competition holdout; single windows reported separately | 73.6% macro-F1 on 100-window averages [[3]](#ref-3) [concurrent] | not reported |
| M05 Sensors | 306-sensor MEG, 0.1-125 Hz, 250 Hz | Whole-head MEG at the dataset's preprocessing | – | standard |
| M06 Processing and decoding | Four-kernel convolution, two S5 blocks per sensor | Convolutional decoder; state-space layers in 2 earlier listened-speech EEG decoders (2) | Conformer, 73.6% holdout macro-F1 (five-seed vote), 55.09% single [[3]](#ref-3) [concurrent] | standard |
| M07 Lexicon and LM | None | No lexicon or language model for isolated phoneme classes | – | not applicable |
| M08 Output | One of 39 phonemes per window | Closed-set phoneme class | – | standard |
| M09 Confirmation | None | None in offline studies | – | not applicable |
| M10 Correction | None | None in offline studies | – | not applicable |
| M11 Reference construction | Dataset phoneme alignment | Forced alignment supplied with the corpus | – | standard |
| M12 Evaluation | Five seeds, mean and SD; p<0.05 with unnamed test | Seeds with spread; organisers' holdout | – | standard |
| M13 Device and cost | Offline, one participant | Offline laboratory MEG | – | standard |

## Where the claims outrun the evidence

- The baseline row (34.82% macro-F1, Table 1) has no stated conditions; the organisers report 60.39% for their reference on 100-sample averages [[2]](#ref-2), MEGConformer 6.10% for the official baseline on the holdout [[3]](#ref-3).
- Without the convolution module, kappa falls to 37.90% against the baseline's 45.71%, with a significance dagger, while accuracy rises to 40.25% from 38.80% (Table 1); the text is silent on it.
- "Consistently surpasses baseline model" (Abstract) holds on the test split only; the leaderboard column has no baseline (Table 1), and MEGState improves on 19 of 39 phonemes (Sec. 4).
- The leaderboard headline (Sec. 4) is a five-model vote that adds 12.67 points<!--calc-->, about twice the claimed architectural gain.

## What the field needs next

- M04: test scores at stated averaging depths (1, 10, 100 windows).
- M03: baseline and Conformer retrained with the prototype sampler, MEGState without it.
- M06: per-sensor against shared-sensor S5 and a Conformer at matched size, ten seeds each.

## Questions for the authors

- Are test samples averaged, and over how many windows?
- Was the baseline trained with the same sampler, epochs and inputs?
- Which test gives p<0.05, over seeds, samples or phonemes?
- Why does removing the convolution module lower kappa below the baseline but raise accuracy?

## Appendix: literature search

Window: prior = first public before 2025-06; [concurrent] 2025-06 to 2026-06; [later] after 2026-06, by month (target first public December 2025, arXiv:2512.17978v1). Candidates merged by title; every candidate given an include or exclude decision; the target's references screened by the same rules.

- M06, neural-signal-state-space-model-decoder. Inclusion rule: speech or language decoders from EEG, MEG, ECoG, sEEG or intracortical recordings whose decoder applies deep state-space layers (S4, S5, Mamba or another structured or selective state-space layer) to the neural signal; classical state-space models, layers applied only to audio, attention detection, studies that only cite such a model, and participant or electrode labels such as S4 are excluded. Slot-filled 7,345 unique studies; keyword matches 90 unique studies in study records plus 179 records from a source-text search of the whole collection; 281 records screened, 11 unique studies included. Prior unique studies 2: deep state-space layers in a listened-speech EEG decoder 2 of 2 [[4]](#ref-4) [[5]](#ref-5); per-sensor state-space layers 0 of 2; MEG input 0 of 2; phoneme classification 0 of 2. [concurrent] 2 besides the target, [later] 6. The group's Cortical-SSM [[8]](#ref-8) is a motor-imagery decoder and falls outside the rule. Papers read: [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3), target. Known-item recall 1.0.
- M03, neural-signal-training-augmentation (topic table appended). Inclusion rule: speech or language decoders from EEG, MEG, ECoG, sEEG or intracortical recordings that perturb or remix real training recordings (noise, shifts and crops, masking, scaling, mixup, injected artifact signals); generated signals, target-only augmentation and artifact removal excluded. Slot-filled 1,526 unique studies; keyword matches 45 unique studies. Mixup screen over the whole collection: 23 records naming mixup in the main text of neural-signal studies; prior studies that train a speech decoder with mixup 1 [[9]](#ref-9); mixup of class-averaged prototypes with balanced label draws 0 of 1; same-phoneme averaging in training and test in the dataset paper [[6]](#ref-6) [concurrent]. [concurrent] mixup users 4. Papers read: [[9]](#ref-9), [[6]](#ref-6), [[3]](#ref-3). Known-item recall 1.0.
- M04 and M12: compared within the LibriBrain protocol [[6]](#ref-6) [[2]](#ref-2) and the concurrent competition entries [[3]](#ref-3) [[7]](#ref-7); MEBM-Phoneme reports a peak of up to 72% on the first half of the holdout.

## References

Numbered by first citation. BibTeX in the same order and keys: [megstate-phoneme-decoding-from-magnetoencephalography-signals.bib](megstate-phoneme-decoding-from-magnetoencephalography-signals.bib).

1. <a id="ref-1"></a>Suzuki, S., Hsu, C. D., Tsao, Y., Sugiura, K. “MEGState: Phoneme Decoding from Magnetoencephalography Signals.” *LibriBrain Competition 2025 at the 39th Conference on Neural Information Processing Systems (NeurIPS 2025); arXiv preprint*, 2025. arXiv:[2512.17978](https://arxiv.org/abs/2512.17978). Target. Fixed version arXiv:2512.17978v1 (19 Dec 2025, 5 pages). [wiki: arxiv-2512.17978](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.17978/article.md)
2. <a id="ref-2"></a>Landau, G., Özdogan, M., Elvers, G., Mantegna, F., Somaiya, P., Jayalath, D., et al. “The 2025 PNPL Competition: Speech Detection and Phoneme Classification in the LibriBrain Dataset.” *NeurIPS Competition Track; arXiv preprint*, 2025. arXiv:[2506.10165](https://arxiv.org/abs/2506.10165). Fixed version arXiv:2506.10165v1 (11 Jun 2025). [concurrent] [wiki: arxiv-2506.10165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.10165/article.md)
3. <a id="ref-3"></a>de Zuazo, X., Saratxaga, I., Navas, E. “MEGConformer: Conformer-Based MEG Decoder for Robust Speech and Phoneme Classification.” *Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026. doi:[10.21437/odyssey.2026-18](https://doi.org/10.21437/odyssey.2026-18). arXiv:[2512.01443](https://arxiv.org/abs/2512.01443). First public as arXiv:2512.01443 (December 2025). [concurrent] [wiki: isca-zuazo26-megconf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zuazo26-megconf/article.md)
4. <a id="ref-4"></a>Lee, J., Kommineni, A., Feng, T., Avramidis, K., Shi, X., Kadiri, S. R., et al. “Toward Fully-End-to-End Listened Speech Decoding from EEG Signals.” *Interspeech*, 2024. doi:[10.21437/Interspeech.2024-223](https://doi.org/10.21437/Interspeech.2024-223). arXiv:[2406.08644](https://arxiv.org/abs/2406.08644). Fixed version arXiv:2406.08644v1 (12 Jun 2024). [wiki: arxiv-2406.08644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.08644/article.md) [wiki: isca-lee24c-e2eeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c-e2eeeg/article.md) [wiki: isca-lee24c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c_interspeech/article.md)
5. <a id="ref-5"></a>Fan, C., Zhang, S., Zhang, J., Pan, Z., Lv, Z. “SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG.” *arXiv preprint*, 2025. arXiv:[2501.10402](https://arxiv.org/abs/2501.10402). Fixed version arXiv:2501.10402v1 (3 Jan 2025). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ssm2mel-state-space-model-to-reconstruct-mel-spectrogram-from-the-eeg) [wiki: arxiv-2501.10402](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.10402/article.md) [wiki: arxiv-2501-10402-ssm2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501-10402-ssm2mel/article.md)
6. <a id="ref-6"></a>Özdogan, M., Landau, G., Elvers, G., Jayalath, D., Somaiya, P., Mantegna, F., et al. “LibriBrain: Over 50 Hours of Within-Subject MEG to Improve Speech Decoding Methods at Scale.” *NeurIPS Datasets and Benchmarks Track; arXiv preprint*, 2025. arXiv:[2506.02098](https://arxiv.org/abs/2506.02098). Fixed version arXiv:2506.02098v1 (2 Jun 2025). [concurrent] [wiki: arxiv-2506.02098](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02098/article.md)
7. <a id="ref-7"></a>Liang, J., Zhang, Z., Li, S., Zheng, L. “MEBM-Phoneme: Multi-scale Enhanced BrainMagic for End-to-End MEG Phoneme Classification.” *arXiv preprint*, 2026. arXiv:[2603.02254](https://arxiv.org/abs/2603.02254). Fixed version arXiv:2603.02254v1 (27 Feb 2026). [concurrent] [wiki: arxiv-2603.02254](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.02254/article.md)
8. <a id="ref-8"></a>Suzuki, S., Nagashima, S., Hirata, M., Sugiura, K. “Cortical-SSM: A Deep State Space Model for EEG and ECoG Motor Imagery Decoding.” *arXiv preprint*, 2025. arXiv:[2510.15371](https://arxiv.org/abs/2510.15371). Cited by the target; first public 17 Oct 2025. [concurrent]
9. <a id="ref-9"></a>Li, H., Fang, Y., Zhang, X., Chen, F., Gao, G. “Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction.” *Interspeech*, 2024. doi:[10.21437/Interspeech.2024-1662](https://doi.org/10.21437/Interspeech.2024-1662). [wiki: isca-li24ga-eeg2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24ga-eeg2mel/article.md) [wiki: isca-li24ga_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24ga_interspeech/article.md)

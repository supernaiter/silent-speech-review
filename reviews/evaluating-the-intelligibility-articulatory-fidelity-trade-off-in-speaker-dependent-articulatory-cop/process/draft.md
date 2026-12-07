# Evaluating the Intelligibility-Articulatory Fidelity Trade-Off in Speaker-Dependent Articulatory Copy Synthesis

Henry Grafé, Vipul Arora, Hugo Van hamme (KU Leuven). arXiv preprint, 2026. [arXiv:2612.07208](https://arxiv.org/abs/2612.07208)

## Verdict

The paper [[1]](#ref-1) changes two components: a frozen learned decoder adds an acoustic loss to VocalTractLab (VTL) inversion (M02), and the evaluation sweeps that loss against ASR word error rate (WER) and EMA correlation (M12). Both are standard: the authors credit the decoder loss to earlier work [[2]](#ref-2), [[3]](#ref-3) (§III-C), acoustic-error training of VTL controls goes back to 2013 [[4]](#ref-4), and 6 of 81 earlier inversion studies score both measured articulation and resynthesized acoustics, one showing that the two rankings diverge [[5]](#ref-5) (Appendix). The headline WER gain, 74.7% to 43.9% (Table I), has no published anchor because Sun et al. report no WER, and the best correlation, 0.291, stays below the 0.32 and 0.34 of the anatomy-inferring variants it builds on [[6]](#ref-6). The trade-off rests on a one-seed sweep in which correlation falls by 0.031 (10.7% relative) while WER falls by 33.7 points (43.4% relative), with no spread and 7 of 8 speakers declining (§V-B) (inference). TensorTract 2, poor on MCD and STOI, has the highest correlation, 0.374, with a WER of 49.9% (Table I), so the data show a trade-off inside one training family, not a property of articulatory copy synthesis. Generalization beyond eight seen speakers and one seed is unsupported, as the authors concede (§VI).

## Against the field, component by component

### M02 Training-only supervision: learned decoder as acoustic loss

**Usual approach:** Of 81 earlier systems that infer articulation from speech, 60 train on measured articulatory targets (pattern match, unique studies, Appendix), as in [[7]](#ref-7). Without EMA, 16 search synthesizer controls against an acoustic cost, e.g. [[8]](#ref-8), [[4]](#ref-4), and 5 train an inverse network on synthesizer-generated pairs, e.g. [[9]](#ref-9) and the baseline [[6]](#ref-6). The paper adds a decoder that turns articulatory error into acoustic error.

**State of the art:** With speech-only training on HPRC, the best published agreement is a mean correlation of 0.34 over 12 simulated EMA sites (MCD 4.70, STOI 0.82, own pipeline) [[6]](#ref-6) (prior, 2022). The paper reaches 0.291 without the decoder loss and 0.260 with it (Table I), 0.05 and 0.08 below, all speakers seen on both sides (inference).

Training forward and inverse networks together "to seek to minimise the acoustic error of the imitation" was proposed in 2005 [[9]](#ref-9). None of the 81 studies uses a learned decoder loss (Appendix), but the target names two that do [[2]](#ref-2), [[3]](#ref-3) and claims only "its integration" (§III-C): standard. Inside the sweep the effect is large: WER 77.6% to 43.9%, STOI 0.724 to 0.815 (Table I). The baseline comparison also changes iterations (60 against 30) and the noise schedule (§III-B, §IV-B); the authors rightly call the sweep "our main evidence for the trade-off" (§V-B).

### M12 Evaluation: intelligibility against articulatory agreement

**Usual approach:** 71 of 81 earlier inversion studies score only agreement with measured articulation (pattern match, upper bound, Appendix); 6 also score a resynthesis acoustically [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7) and 4 score only acoustics or listeners, e.g. [[8]](#ref-8). The paper adds Whisper-small WER of the resynthesis (12.5% on originals, §IV-C), used by 0 of 81 but by [[2]](#ref-2), [[10]](#ref-10).

**State of the art:** As for M02, 0.34 with speech-only training [[6]](#ref-6). With EMA in training and two speakers held out, HPRC inversion reaches 0.784 [[7]](#ref-7) (prior, 2023), the reference for the authors' proposal to train with EMA (§VI).

The divergence is known: two methods "performed similarly in terms of EMA RMS error and correlation" but not "in terms of synthetic acoustic error" [[5]](#ref-5). The additions are the sweep and chance controls (0.006-0.011 mismatched, below 0.139 for the best shift, §V-C): standard. Table I carries no spread, unlike the per-articulator deviations in [[6]](#ref-6).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read speech, two rates (HPRC) | Read speech with EMA | – | standard |
| M02 Training-only supervision | VTL pairs plus frozen decoder acoustic loss | Measured targets (pattern match 60) | EMA r 0.34, STOI 0.82, 2022 [[6]](#ref-6) | standard |
| M03 Training and adaptation | Speaker-dependent random split | Random split in the lineage | – | standard |
| M04 Use-time action | Voiced read speech | Voiced speech | – | standard |
| M05 Sensors | Audio; EMA for evaluation only | Audio input | – | standard |
| M06 Processing and decoding | Conformer to VTL motor and anatomy parameters | Inverse network to synthesizer controls | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | VTL waveform and trajectories | Trajectories | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Denoised audio; simulated EMA sites | Recorded audio and EMA | – | standard |
| M12 Evaluation | WER, STOI, MCD, EMA r; four-point sweep, one seed | Measured-articulation agreement only (pattern match 71) | EMA r 0.34, 2022 [[6]](#ref-6) | standard |
| M13 Device and cost | Offline software | Offline | – | not applicable |

## Where the claims outrun the evidence

- The baselines are left unreconciled with published values: on split sizes two utterances apart (§IV-A) and the lineage's correlation recipe [[11]](#ref-11), MixNet gives 0.156 (Table I) against 0.28 to 0.34 published [[6]](#ref-6). Acoustic references are denoised here (§IV-A), so STOI and MCD are not comparable.
- One seed and 7 of 8 speakers (§V-B): a two-sided sign test on 7 of 8 gives p = 0.07, with no interval for the 0.031 drop (inference).
- "Degradation is concentrated in specific tracking dimensions" (Abstract) understates a redistribution: Upper Lip Z falls from about 0.31 to 0.13 while Lower Lip Z rises from about 0.22 to 0.37 (Fig. 3; the gain is reported in §V-D). Tongue Dorsum Z is below zero for every system yet enters the signed mean (§IV-C, Fig. 3).
- The trade-off is shown for one family; the authors caution that TensorTract 2 differs (§V-A).

## What the field needs next

- M12: three or more seeds and held-out speakers, as in [[7]](#ref-7), with spread per sweep point.
- M02: add EMA supervision on part of the data to the decoder loss (§VI) and test whether WER still falls when correlation stays near the EMA-supervised level.
- M06: report the decoder's fidelity to VTL on held-out trajectories; it is the articulatory-to-acoustic step that EMA- and magnet-based silent speech interfaces need.
- M11: score MCD, STOI and WER against original references too.

## Questions for the authors

- What spread do WER and correlation show across seeds, and what are the eight per-speaker correlations?
- Why does MixNet reach 0.156 against 0.28 to 0.34 published, and does the Conformer baseline infer anatomy?
- Which noise schedule do the baselines use?
- How closely does the decoder reproduce VTL spectrograms for held-out trajectories?
- Is WER scored on denoised or original audio?

## Appendix: literature search

One population serves both topics. Inclusion rule: studies whose system estimates articulatory parameters, trajectories or vocal-tract shapes from the acoustic speech signal (with or without video), by supervised regression, codebook or analysis-by-synthesis search, or training on synthesizer-generated pairs. Excluded: forward articulatory-to-acoustic synthesis only, non-acoustic inputs (EMA, ultrasound, MRI, video, EMG, EEG), speech-to-EMG, phoneme- or text-driven articulation, inversion used only as a front end for recognition, verification, conversion or analysis, corpora without an inversion system, reviews and neuroscience studies; versions merged by title. Prior = first public before 2026-06; [concurrent] 2026-06 to 2027-06 (target first public 2026-12).

Candidates: 301 records. Decisions: include 82 unique studies (81 prior, 1 [concurrent]), exclude 219 records (4 of them merged versions), 0 unclassified. Same-group priors: none in the population, and the target cites none by its authors.

- M02 articulatory-inversion-acoustic-training-signal. Inclusion rule as above; slot-filled M02 31 unique studies across all papers. Designs among the 81 prior (pattern match, unique studies, classes from title and abstract): measured articulatory targets 60; synthesizer or model with an acoustic matching cost 16; inverse model on synthesizer-generated pairs with an articulatory-space loss 5; learned differentiable decoder used as an acoustic loss 0 (cited by the target: [[2]](#ref-2), [[3]](#ref-3)). Read in full: [[6]](#ref-6), [[4]](#ref-4), [[9]](#ref-9), [[8]](#ref-8), [[7]](#ref-7). Known-item recall 1.0 (5 known items).
- M12 articulatory-inversion-evaluation. Inclusion rule as above. Designs among the 81 prior (pattern match, unique studies): measured-articulation agreement only 71 (upper bound); both articulatory agreement and acoustic or perceptual scoring of a resynthesis 6; acoustic or perceptual scoring only 4; ASR WER of the resynthesis 0 (cited by the target: [[2]](#ref-2), [[10]](#ref-10)). Read in full: [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8), [[7]](#ref-7). Known-item recall 1.0 (5 known items).

## References

Numbered by first citation. BibTeX in the same order and keys: [evaluating-the-intelligibility-articulatory-fidelity-trade-off-in-speaker-dependent-articulatory-cop.bib](evaluating-the-intelligibility-articulatory-fidelity-trade-off-in-speaker-dependent-articulatory-cop.bib).

1. <a id="ref-1"></a>Grafé, H., Arora, V., Van hamme, H. “Evaluating the Intelligibility-Articulatory Fidelity Trade-Off in Speaker-Dependent Articulatory Copy Synthesis.” *arXiv preprint*, 2026. arXiv:[2612.07208](https://arxiv.org/abs/2612.07208). Target.
2. <a id="ref-2"></a>Gao, Y., Birkholz, P., Li, Y. “Articulatory Copy Synthesis Based on the Speech Synthesizer VocalTractLab and Convolutional Recurrent Neural Networks.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 1845-1858. doi:[10.1109/TASLP.2024.3372874](https://doi.org/10.1109/TASLP.2024.3372874). Cited by the target; articulatory-to-acoustic decoder loss, WER evaluation.
3. <a id="ref-3"></a>Krug, P. K., Wagner, C., Birkholz, P., Stich, T. “Precisely Controllable Neural Speech Synthesis.” *Proc. IEEE ICASSP 2025*, 2025. doi:[10.1109/ICASSP49660.2025.10890772](https://doi.org/10.1109/ICASSP49660.2025.10890772). Cited by the target; TensorTract 2 reference system.
4. <a id="ref-4"></a>Prom-on, S., Birkholz, P., Xu, Y. “Training an Articulatory Synthesizer with Continuous Acoustic Data.” *Proc. Interspeech 2013*, 2013. doi:[10.21437/Interspeech.2013-98](https://doi.org/10.21437/Interspeech.2013-98). Prior; VocalTractLab controls learned on an acoustic error, compared with EMA. [wiki: isca-promon13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-promon13_interspeech/article.md)
5. <a id="ref-5"></a>Richmond, K., Ling, Z., Yamagishi, J., Uría, B. “On the Evaluation of Inversion Mapping Performance in the Acoustic Domain.” *Proc. Interspeech 2013*, 2013. doi:[10.21437/Interspeech.2013-179](https://doi.org/10.21437/Interspeech.2013-179). Prior; articulatory and acoustic-domain evaluation of inversion. [wiki: isca-richmond13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-richmond13_interspeech/article.md)
6. <a id="ref-6"></a>Sun, Y., Huang, Q., Wu, X. “Unsupervised Acoustic-to-Articulatory Inversion with Variable Vocal Tract Anatomy.” *Proc. Interspeech 2022*, 2022, 4656-4660. doi:[10.21437/Interspeech.2022-477](https://doi.org/10.21437/Interspeech.2022-477). Baseline lineage; speech-only training, EMA for evaluation. [wiki: isca-sun22b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sun22b_interspeech/article.md)
7. <a id="ref-7"></a>Wu, P., Chen, L., Cho, C. J., Watanabe, S., Goldstein, L., Black, A. W., et al. “Speaker-Independent Acoustic-to-Articulatory Speech Inversion.” *Proc. IEEE ICASSP 2023*, 2023. doi:[10.1109/ICASSP49357.2023.10096796](https://doi.org/10.1109/ICASSP49357.2023.10096796). arXiv:[2302.06774](https://arxiv.org/abs/2302.06774). Prior; EMA-supervised inversion on HPRC with held-out speakers. [wiki: arxiv-2302.06774](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.06774/article.md)
8. <a id="ref-8"></a>Gao, Y., Stone, S., Birkholz, P. “Articulatory Copy Synthesis Based on a Genetic Algorithm.” *Proc. Interspeech 2019*, 2019, 3770-3774. doi:[10.21437/Interspeech.2019-1334](https://doi.org/10.21437/Interspeech.2019-1334). Prior; VocalTractLab copy synthesis with acoustic and perceptual scoring. [wiki: isca-gao19e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gao19e_interspeech/article.md)
9. <a id="ref-9"></a>Huckvale, M., Howard, I. “Teaching a Vocal Tract Simulation to Imitate Stop Consonants.” *Proc. Interspeech 2005*, 2005. doi:[10.21437/Interspeech.2005-848](https://doi.org/10.21437/Interspeech.2005-848). Prior; inverse network trained on synthesizer babble. [wiki: isca-huckvale05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-huckvale05_interspeech/article.md)
10. <a id="ref-10"></a>McGhee, C., Knill, K., Gales, M. “Highly Intelligible Speaker-Independent Articulatory Synthesis.” *Proc. Interspeech 2024*, 2024, 3375-3379. doi:[10.21437/Interspeech.2024-1160](https://doi.org/10.21437/Interspeech.2024-1160). Cited by the target; ASR WER for articulatory synthesis.
11. <a id="ref-11"></a>Sun, Y., Huang, Q., Wu, X. “Unsupervised Inference of Physiologically Meaningful Articulatory Trajectories with VocalTractLab.” *Proc. Interspeech 2022*, 2022, 4661-4665. doi:[10.21437/Interspeech.2022-659](https://doi.org/10.21437/Interspeech.2022-659). Cited by the target; source of its baselines.

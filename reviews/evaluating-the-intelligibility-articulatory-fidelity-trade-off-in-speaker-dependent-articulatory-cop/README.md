# Evaluating the Intelligibility-Articulatory Fidelity Trade-Off in Speaker-Dependent Articulatory Copy Synthesis

Henry Grafé, Vipul Arora, Hugo Van hamme (KU Leuven). arXiv preprint, 2026. [arXiv:2612.07208](https://arxiv.org/abs/2612.07208)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | R e a d   s p e e c h ,   t w o   r a t e s   ( H P R C ) | Read speech with EMA |  | ● Standard (Same corpus and task as the baseline lineage.) |
| M02 Teacher signal | V T L   p a i r s   p l u s   f r o z e n   d e c o d e r   a c o u s t i c   l o s s | Measured targets | 65 of 91 | ● Standard (26 of 91 train without EMA; 4 of them through a learned acoustic surrogate, as TensorTract did in 2023; one seed.) |
| M03 Train / calibrate | S p e a k e r - d e p e n d e n t   r a n d o m   s p l i t | Random split in the lineage |  | ● Standard (Split follows the baseline lineage; held-out-speaker testing on HPRC exists [@wu2023siaai].) |
| M04 Use-time act | V o i c e d   r e a d   s p e e c h | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | A u d i o ;   E M A   f o r   e v a l u a t i o n   o n l y | Audio input |  | ● Standard (Unchanged from the lineage.) |
| M06 Decoding | C o n f o r m e r   t o   V T L   m o t o r   a n d   a n a t o m y   p a r a m e t e r s | Inverse network to synthesizer controls |  | ● Standard (Lineage of Sun et al. 2022; decoder fidelity to VTL not reported.) |
| M07 Runtime aids | N o n e | None |  | – Not applicable (No lexicon or language model at use time.) |
| M08 Output | V T L   w a v e f o r m   a n d   t r a j e c t o r i e s | Trajectories |  | ● Standard (Unchanged.) |
| M09 Confirmation | N o n e | None |  | – Not applicable (Offline analysis.) |
| M10 Correction | N o n e | None |  | – Not applicable (Offline analysis.) |
| M11 Eval reference | D e n o i s e d   a u d i o ;   s i m u l a t e d   E M A   s i t e s | Recorded audio and EMA |  | ● Standard (EMA recipe follows [@sun2022physio]; acoustic references denoised with DeepFilterNet 3.) |
| M12 Evaluation | W E R ,   S T O I ,   M C D ,   E M A   r ;   f o u r - p o i n t   s w e e p ,   o n e   s e e d | Measured-articulation agreement only | 75 of 91 | ● Standard (Joint scoring in 8 of 91 and ASR WER in 3 of 91 earlier studies; acoustic-articulatory divergence shown in 2013 and on HPRC in 2022; no seed spread.) |
| M13 Hardware & limits | O f f l i n e   s o f t w a r e | Offline |  | – Not applicable (No device.) |

</details>

## Verdict

The paper [[1]](#ref-1) adds a frozen learned decoder's acoustic loss to VocalTractLab (VTL) inversion (M02) and sweeps it against ASR word error rate (WER) and EMA correlation (M12). Both are standard: TensorTract trained its inverse model through a frozen learned forward model and scored VTL resynthesis by WER [[2]](#ref-2), and on the same HPRC pipeline a policy-gradient system did well on MCD and STOI at a correlation of 0.10 [[3]](#ref-3) (Appendix). The best correlation, 0.291 without the decoder loss, equals the reimplemented baseline (0.289, Table I), itself below the 0.34 published under the lineage's own pipeline [[3]](#ref-3). WER of an inversion resynthesis appears in 3 of 91 earlier studies, none on HPRC with speakers seen (Appendix); the gain from 74.7% to 43.9% has one anchor, TensorTract 2 at 49.9% with the highest correlation, 0.374 (Table I). The trade-off rests on a one-seed sweep: correlation falls by 0.031 (10.7% relative), WER by 33.7 points (43.4% relative), 7 of 8 speakers declining (§V-B, §VI) (inference). The authors limit it to their setting (§I, §V-B); the title states it generally, and TensorTract 2 shows higher correlation with moderate WER.

## Against the field, component by component

### M02 Training-only supervision: learned decoder as acoustic loss

**Usual approach:** Of 91 earlier systems that infer articulation from speech, 65 train on measured articulatory targets (pattern match, unique studies, Appendix), as in [[4]](#ref-4). The target uses no EMA in training; of the other 26, 16 search synthesizer controls against an acoustic cost, e.g. [[5]](#ref-5), 6 train on synthesizer-generated pairs with an articulatory loss, e.g. the baseline [[3]](#ref-3), and 4 train through a learned acoustic surrogate, a frozen forward model [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7) or a critic [[8]](#ref-8).

**State of the art:** With speech-only training on HPRC and every speaker seen, the published mean correlation over 12 simulated EMA sites is 0.34 (MCD 4.70, STOI 0.82, own pipeline) [[3]](#ref-3), [[9]](#ref-9) (prior, 2022). Under the target's pipeline TensorTract 2 reaches 0.374, not speaker-dependent (§IV-D, Table I).

TensorTract trained "using the motor loss, the acoustic forward loss via the frozen" forward model [[2]](#ref-2); the authors credit the decoder loss to that line and to Gao et al. (§III-C): standard. Baselines run 60 iterations against 30 to match optimizer steps (§IV-B); whether they share the shortened noise schedule is not stated (§III-B). The sweep holds both fixed, the authors' "main evidence for the trade-off" (§V-B).

### M12 Evaluation: intelligibility against articulatory agreement

**Usual approach:** 75 of 91 earlier inversion studies score only agreement with measured articulation (pattern match, upper bound, Appendix); 8 also score the resynthesis acoustically, e.g. [[10]](#ref-10), and 8 score acoustics or listeners only, e.g. [[11]](#ref-11). ASR WER of the resynthesis appears in 3 of 91 [[2]](#ref-2), [[6]](#ref-6), [[12]](#ref-12); the paper uses Whisper-small (12.5% on originals, §IV-C).

**State of the art:** As for M02. With EMA in training and two speakers held out, HPRC inversion reaches 0.784 on nine tract variables, a different target space [[4]](#ref-4) (prior, 2023). SPARC pairs 0.761 on HPRC (per-speaker linear alignment) with 5.43% WER on LibriTTS-R [[12]](#ref-12) (prior, 2024).

The divergence is known: two methods "performed similarly in terms of EMA RMS error and correlation" but not "in terms of synthetic acoustic error" [[10]](#ref-10), and on HPRC a policy-gradient network did well on MCD and STOI while its correlation was "far worse" (0.10 against 0.34) [[3]](#ref-3). The additions are the sweep and chance controls (0.006-0.011 mismatched, below 0.139 for the best shift, §V-C): standard. Table I and Fig. 2 carry no spread; the intervals in Fig. 3 are across utterances, not seeds.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read speech, two rates (HPRC) | Read speech with EMA | – | standard |
| M02 Training-only supervision | VTL pairs plus frozen decoder acoustic loss | Measured targets (pattern match 65) | EMA r 0.34, speech-only, speakers seen, 2022 [[3]](#ref-3); TT2 0.374 (Table I) | standard |
| M03 Training and adaptation | Speaker-dependent random split | Random split in the lineage | – | standard |
| M04 Use-time action | Voiced read speech | Voiced speech | – | standard |
| M05 Sensors | Audio; EMA for evaluation only | Audio input | – | standard |
| M06 Processing and decoding | Conformer to VTL motor and anatomy parameters | Inverse network to synthesizer controls | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | VTL waveform and trajectories | Trajectories | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Denoised audio; simulated EMA sites | Recorded audio and EMA | – | standard |
| M12 Evaluation | WER, STOI, MCD, EMA r; four-point sweep, one seed | Measured-articulation agreement only (pattern match 75) | EMA r 0.34, speech-only, speakers seen, 2022 [[3]](#ref-3); TT2 0.374 (Table I) | standard |
| M13 Device and cost | Offline software | Offline | – | not applicable |

## Where the claims outrun the evidence

- Reimplementing [[3]](#ref-3) on a split two utterances apart (§IV-A, §IV-D), MixNet scores 0.156 (Table I) against 0.34 published, left unreconciled; denoised references (§IV-A) make STOI and MCD incomparable too.
- With one seed, as the authors note (§VI), and 7 of 8 speakers declining (§V-B), a two-sided sign test gives p = 0.07, with no interval for the 0.031 drop (inference).
- That "this degradation is concentrated in specific" tracking dimensions (Abstract) fits Fig. 3 poorly: the Upper Lip Z loss (about 0.17) is offset by the Lower Lip Z gain (0.16, §V-D), and the net drop comes from 8 of the other 10 sites, four by 0.06 to 0.08, (inference, Fig. 3). Tongue Dorsum Z is negative for both VTL systems yet enters the signed mean (§IV-C, Fig. 3).
- The authors limit the trade-off to "this setting" (§I, §V-B) and caution about TensorTract 2 (§V-A), but the title and the abstract's closing recommendation state it generally.

## What the field needs next

- M12: three or more seeds and held-out speakers [[4]](#ref-4), with spread per sweep point.
- M02: add EMA supervision on part of the data to the decoder loss (§VI) and test whether WER still falls when correlation stays near the EMA-supervised level.
- M06: report the decoder's fidelity to VTL on held-out trajectories and whether the encoder exploits its errors [[2]](#ref-2).
- M11: score MCD and STOI against original references and report Whisper WER on the denoised inputs.

## Questions for the authors

- What spread do WER and correlation show across seeds, and what are the eight per-speaker correlations?
- Why does MixNet reach 0.156 against 0.34 published, and does the Conformer baseline infer anatomy?
- What WER does Whisper-small give on the denoised test inputs?

## Appendix: literature search

One population serves both topics. Inclusion rule: studies whose system estimates articulatory parameters, trajectories or vocal-tract shapes from the acoustic speech signal (with or without video), by supervised regression, codebook or analysis-by-synthesis search, or training on synthesizer-generated pairs. Excluded: forward articulatory-to-acoustic synthesis only, non-acoustic inputs (EMA, ultrasound, MRI, video, EMG, EEG), speech-to-EMG, phoneme- or text-driven articulation, inversion used only as a front end for recognition, verification, conversion or analysis, corpora without an inversion system, reviews and neuroscience studies; versions merged by title. Prior = first public before 2026-06; [concurrent] 2026-06 to 2027-06 (target first public 2026-12).

Candidates: 311 records, 0 unclassified. Decisions: include 92 unique studies (91 prior, 1 [concurrent]), exclude 219 records (4 of them merged versions). Same-group priors: none in the population, and the target cites none by its authors.

- M02 articulatory-inversion-acoustic-training-signal. Inclusion rule as above. Designs among the 91 prior (pattern match, unique studies, classes from title and abstract): measured articulatory targets 65; synthesizer or model with an acoustic matching cost 16; inverse model on synthesizer-generated pairs with an articulatory-space loss only 6; learned differentiable surrogate of the synthesizer's acoustics (frozen forward model or critic) 4 [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8). Read in full: [[3]](#ref-3), [[9]](#ref-9), [[2]](#ref-2), [[5]](#ref-5), [[13]](#ref-13), [[11]](#ref-11), [[4]](#ref-4).
- M12 articulatory-inversion-evaluation. Inclusion rule as above. Designs among the 91 prior (pattern match, unique studies): measured-articulation agreement only 75 (upper bound); both articulatory agreement and acoustic or perceptual scoring of a resynthesis 8; acoustic or perceptual scoring only 8; ASR WER of the resynthesis 3, across these classes [[2]](#ref-2), [[6]](#ref-6), [[12]](#ref-12). Read in full: [[3]](#ref-3), [[9]](#ref-9), [[10]](#ref-10), [[12]](#ref-12), [[2]](#ref-2), [[11]](#ref-11), [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Grafé, H., Arora, V., Van hamme, H. “Evaluating the Intelligibility-Articulatory Fidelity Trade-Off in Speaker-Dependent Articulatory Copy Synthesis.” *arXiv preprint*, 2026. arXiv:[2612.07208](https://arxiv.org/abs/2612.07208). Target.
2. <a id="ref-2"></a>Krug, P. K., Birkholz, P., Gerazov, B., van Niekerk, D. R., Xu, A., Xu, Y. “Self-Supervised Solution to the Control Problem of Articulatory Synthesis.” *Proc. Interspeech 2023*, 2023, 4329-4333. doi:[10.21437/Interspeech.2023-2173](https://doi.org/10.21437/Interspeech.2023-2173). Prior; TensorTract, inverse model trained through a frozen learned forward model, scored by ASR WER.
3. <a id="ref-3"></a>Sun, Y., Huang, Q., Wu, X. “Unsupervised Inference of Physiologically Meaningful Articulatory Trajectories with VocalTractLab.” *Proc. Interspeech 2022*, 2022, 4661-4665. doi:[10.21437/Interspeech.2022-659](https://doi.org/10.21437/Interspeech.2022-659). Prior; MixNet copy-synthesis system with anatomy, source of the target baselines; also reports a DPG baseline.
4. <a id="ref-4"></a>Wu, P., Chen, L., Cho, C. J., Watanabe, S., Goldstein, L., Black, A. W., et al. “Speaker-Independent Acoustic-to-Articulatory Speech Inversion.” *Proc. IEEE ICASSP 2023*, 2023. doi:[10.1109/ICASSP49357.2023.10096796](https://doi.org/10.1109/ICASSP49357.2023.10096796). arXiv:[2302.06774](https://arxiv.org/abs/2302.06774). Prior; EMA-supervised inversion on HPRC with held-out speakers. [wiki: arxiv-2302.06774](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.06774/article.md)
5. <a id="ref-5"></a>Prom-on, S., Birkholz, P., Xu, Y. “Training an Articulatory Synthesizer with Continuous Acoustic Data.” *Proc. Interspeech 2013*, 2013. doi:[10.21437/Interspeech.2013-98](https://doi.org/10.21437/Interspeech.2013-98). Prior; VocalTractLab controls learned on an acoustic error, compared with EMA. [wiki: isca-promon13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-promon13_interspeech/article.md)
6. <a id="ref-6"></a>Gao, Y., Birkholz, P., Li, Y. “Articulatory Copy Synthesis Based on the Speech Synthesizer VocalTractLab and Convolutional Recurrent Neural Networks.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 1845-1858. doi:[10.1109/TASLP.2024.3372874](https://doi.org/10.1109/TASLP.2024.3372874). Prior; VTL copy synthesis with an acoustic-loss regularizer, scored by ASR.
7. <a id="ref-7"></a>Krug, P. K., Wagner, C., Birkholz, P., Stich, T. “Precisely Controllable Neural Speech Synthesis.” *Proc. IEEE ICASSP 2025*, 2025. doi:[10.1109/ICASSP49660.2025.10890772](https://doi.org/10.1109/ICASSP49660.2025.10890772). Prior; TensorTract 2, VTL-trajectory-based neural synthesis.
8. <a id="ref-8"></a>Shibata, H., Zhang, M., Shinozaki, T. “Unsupervised Acoustic-to-Articulatory Inversion Neural Network Learning Based on Deterministic Policy Gradient.” *Proc. IEEE Spoken Language Technology Workshop (SLT)*, 2021, 530-537. doi:[10.1109/SLT48900.2021.9383554](https://doi.org/10.1109/SLT48900.2021.9383554). Prior; inverse network trained with a learned critic of the acoustic reward.
9. <a id="ref-9"></a>Sun, Y., Huang, Q., Wu, X. “Unsupervised Acoustic-to-Articulatory Inversion with Variable Vocal Tract Anatomy.” *Proc. Interspeech 2022*, 2022, 4656-4660. doi:[10.21437/Interspeech.2022-477](https://doi.org/10.21437/Interspeech.2022-477). Baseline lineage; speech-only training, EMA for evaluation. [wiki: isca-sun22b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sun22b_interspeech/article.md)
10. <a id="ref-10"></a>Richmond, K., Ling, Z., Yamagishi, J., Uría, B. “On the Evaluation of Inversion Mapping Performance in the Acoustic Domain.” *Proc. Interspeech 2013*, 2013. doi:[10.21437/Interspeech.2013-179](https://doi.org/10.21437/Interspeech.2013-179). Prior; articulatory and acoustic-domain evaluation of inversion. [wiki: isca-richmond13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-richmond13_interspeech/article.md)
11. <a id="ref-11"></a>Gao, Y., Stone, S., Birkholz, P. “Articulatory Copy Synthesis Based on a Genetic Algorithm.” *Proc. Interspeech 2019*, 2019, 3770-3774. doi:[10.21437/Interspeech.2019-1334](https://doi.org/10.21437/Interspeech.2019-1334). Prior; VocalTractLab copy synthesis with acoustic and perceptual scoring. [wiki: isca-gao19e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gao19e_interspeech/article.md)
12. <a id="ref-12"></a>Cho, C. J., Wu, P., Prabhune, T. S., Agarwal, D., Anumanchipalli, G. K. “Coding Speech Through Vocal Tract Kinematics.” *IEEE Journal of Selected Topics in Signal Processing*, 2024, 18, 1427-1440. doi:[10.1109/JSTSP.2024.3497655](https://doi.org/10.1109/JSTSP.2024.3497655). arXiv:[2406.12998](https://arxiv.org/abs/2406.12998). Prior; SPARC, inversion plus neural resynthesis scored by HPRC correlation and Whisper WER.
13. <a id="ref-13"></a>Huckvale, M., Howard, I. “Teaching a Vocal Tract Simulation to Imitate Stop Consonants.” *Proc. Interspeech 2005*, 2005. doi:[10.21437/Interspeech.2005-848](https://doi.org/10.21437/Interspeech.2005-848). Prior; inverse network trained on synthesizer babble. [wiki: isca-huckvale05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-huckvale05_interspeech/article.md)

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
- [`components/M02/articulatory-inversion-acoustic-training-signal.csv`](../../components/M02/articulatory-inversion-acoustic-training-signal.csv): M02 topic "articulatory-inversion-acoustic-training-signal", every candidate paper with its decision (31 slot-filled, 83 pattern match, usual design in 65, 9 read in full)
- [`components/M12/articulatory-inversion-evaluation.csv`](../../components/M12/articulatory-inversion-evaluation.csv): M12 topic "articulatory-inversion-evaluation", every candidate paper with its decision (6960 slot-filled, 83 pattern match, usual design in 75, 9 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [NasoVoce: A Nose-Mounted Low-Audibility Speech Interface for Always-Available Speech Interaction](../nasovoce/) (2026). Nose-pad mic plus vibration sensor (M05) and dual-input fusion (M06) are standard; noise is added to the mic only, so the robustness claim is untested in real noise (M12, behind).
- [SoniSpeech: A Large-Scale Open-Vocabulary Tri-Modal Dataset for Wearable Silent Speech Interfaces](../sonispeech-a-large-scale-open-vocabulary-tri-modal-dataset-for-wearable-silent-speech-interfaces/) (2026). Open-vocabulary acoustic sensing on glasses (M05) and a one-speaker paired corpus (M11) are standard; voiced-data gains follow 2020 EMG work; one-speaker tests without spread lag the field (M12).
- [Poster: Recognizing Hidden-in-the-Ear Private Key for Reliable Silent Speech Interface Using Multi-Task Learning](../poster-recognizing-hidden-in-the-ear-private-key-for-reliable-silent-speech-interface-using-mult/) (2025). Sensing, shared model and joint word-plus-identity output are each standard; whisper adds nothing over the 91.4% ultrasonic-only baseline, and impostors are training participants (M12 behind).
- [Silent Speech Sentence Recognition with Six-Axis Accelerometers using Conformer and CTC Algorithm](../silent-speech-sentence-recognition-with-six-axis-accelerometers-using-conformer-and-ctc-algorith/) (2025). CTC decoder (M06), concatenated training sentences (M03) and six IMUs (M05) are standard: CTC silent-phrase decoding predates it; 97.17% is a word ratio on 4 people, split unstated.
- [Ultrasensitive Textile Strain Sensors Redefine Wearable Silent Speech Interfaces with High Machine Learning Efficiency](../ultrasensitive-textile-strain-sensors-redefine-wearable-silent-speech-interfaces-with-high-machine-learning-efficiency/) (2024). Standard sensor (M05) and decoder (M06): one throat strain channel, small CNN. 95.25% on 20 words, with split grouping and production mode unstated, does not show silent, session-independent decoding.
- [Unvoiced: Designing an LLM-assisted Unvoiced User Interface using Earables](../unvoiced-designing-an-llm-assisted-unvoiced-user-interface-using-earables/) (2024). Twin-IMU earable captures jaw motion during unvoiced speech; spectrograms are transcribed by Whisper and gaps filled by GPT-4, giving 93-99% task completion and 0.07-0.14 WER across 19 users.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

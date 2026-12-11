# EMA2S: An End-to-End Multimodal Articulatory-to-Speech System

Yu-Wen Chen, Kuo-Hsuan Hung, Shang-Yi Chuang, Jonathan Sherman, Wen-Chin Huang, Xugang Lu, Yu Tsao. IEEE ISCAS, 2021. [doi:10.1109/ISCAS51556.2021.9401485](https://doi.org/10.1109/ISCAS51556.2021.9401485) · [arXiv:2102.03786](https://arxiv.org/abs/2102.03786)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read-aloud sentences, voiced | Reading tasks |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Match a spectral encoder's embedding | Direct regression from paired audio | 8 of 8,995 | ● Standard (Latent targets in lip video since 2017.) |
| M03 Train / calibrate | Pooled speakers; JNAS vocoder | Per-corpus training |  | ● Standard (Unchanged.) |
| M04 Use-time act | Voiced speech with EMA | Voiced articulation |  | ● Standard (Unchanged.) |
| M05 Sensing | Nine EMA coils; four-coil subset | EMA coils on lips, jaw, tongue |  | ● Standard (Four-coil subset shown as bars only (Fig. 5).) |
| M06 Decoding | EMA to spectrogram, Parallel WaveGAN | Parametric vocoder features | 8 of 8,995 | ● Standard (Neural vocoder used for ECoG in 2018 [@angrick2019speech].) |
| M07 Runtime aids | None | No language model |  | ● Standard (Unchanged.) |
| M08 Output | Waveform in the recorded voice | Synthesized audio |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Same-speaker 304/50 split | Within-corpus splits |  | ● Standard (Same speakers in training and test.) |
| M12 Evaluation | MCD, PESQ, STOI, ASR CCR; A/B preference | No listener identification or transcription | 5 of 8,995 | ● Standard (Quality preference only.) |
| M13 Hardware & limits | Laboratory EMA, offline | Laboratory recording |  | – Not applicable (Offline study.) |

</details>

## Verdict

EMA2S [[1]](#ref-1) reached 7.176 dB MCD and a 0.868 ASR character correct rate against 7.815 dB and 0.818 for the authors' re-run of the BLSTM-WORLD system of [[2]](#ref-2) on a three-speaker NTT EMA split that no other EMA-to-speech study reports on (§IV-A), so no matched comparison exists then or now; earlier EMA systems reported 4.801 to 5.59 dB MCD on other corpora [[2]](#ref-2) [[3]](#ref-3), and today's best, 18.5% listener WER for one MNGU0 speaker with F0 from the recorded speech [[4]](#ref-4), differs in corpus, input and measure. The re-run drops the deltas and MLPG of the original (§IV-B), so the 0.64 dB MCD margin is over a weakened baseline<!--calc-->. Both changed components are standard: none of the 8 earlier EMA or PMA synthesizers with source text used a neural vocoder or a speech-latent target (Appendix), but an ECoG decoder voiced its spectrogram with a pretrained WaveNet in 2018 [[5]](#ref-5) and two lip-video systems trained against a speech autoencoder's bottleneck [[6]](#ref-6) [[7]](#ref-7). The spectrogram loss alone loses to WORLD on all four metrics and the mel loss carries most of the gain (Table I); the listening test shows a quality preference, not intelligibility.

## Against the field, component by component

### M06 Processing: spectrogram mapping with a neural vocoder

**Usual approach:** All 8 earlier EMA or PMA synthesizers with source text (25 earlier studies in all, Appendix) voiced parametric features with STRAIGHT, WORLD or MLSA, as the authors note (§I); the baseline lineage drives WORLD from a BLSTM with deltas and MLPG [[2]](#ref-2). EMA2S turns its 513-bin spectrogram into a mel-spectrogram for a Parallel WaveGAN pretrained on JNAS; no adaptation is reported (§III-A, §IV-A).

**State of the art:** A [later] 2022 HiFi-GAN-based model reaches 18.5% listener WER for one MNGU0 speaker with F0 from the recorded speech [[4]](#ref-4), against 30.1% for BLSTM-WORLD with F0 predicted from EMA [[2]](#ref-2); EMA2S gives no comparable number.

An ECoG decoder voiced a predicted log-mel spectrogram with a WaveNet trained on a much larger corpus in 2018 [[5]](#ref-5); EMA2S carries that design to EMA, and its ablation shows the vocoder is not what wins. S I (spectrogram loss only) is worse than the WORLD baseline on MCD (8.264 vs 7.815 dB, 5.7% worse), PESQ, STOI and CCR (Table I)<!--calc-->. Adding the mel loss (S II) beats the baseline on all four and lowers MCD by 11.3% relative to S I<!--calc-->. Targets, normalization and vocoder all differ from a baseline that also lacks MLPG (§IV-B), so the final 8.2% MCD gain is not the end-to-end design's<!--calc-->. Verdict: standard.

### M02 Training-only supervision: speech-latent target

**Usual approach:** All 8 earlier EMA or PMA synthesizers with source text regress acoustic features directly, as the baseline does [[2]](#ref-2), and none trains through a speech latent (Appendix). Two earlier lip-video systems predicted a speech autoencoder's bottleneck [[6]](#ref-6) [[7]](#ref-7), as did an ECoG study of listened speech [[8]](#ref-8). EMA2S pulls the EMA embedding toward a jointly trained spectral encoder's embedding while the decoder keeps training (§III-B).

**State of the art:** A [later] 2024 deep feature loss aligns articulatory encoders with each other, not with a speech encoder [[9]](#ref-9); WER falls in three of four pairs (voiced EMG 18.091% vs 18.866%) and rises for tri-modal MRI (41.326% vs 39.005%, Tables 3-4).

EMA2S takes the deep feature loss from speech denoising and cites none of the latent-target studies (Appendix). Its own evidence for the cross-modal loss is thin: added to the mel-loss system it moves MCD from 7.334 to 7.176 dB (2.2%) and CCR from 0.841 to 0.868 (3.2%), one run each<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read-aloud sentences, voiced | Reading tasks | – | standard |
| M02 Training-only supervision | Match a spectral encoder's embedding | Direct regression from paired audio (8) | 18.09% WER, EMG, a related loss [[9]](#ref-9) | standard |
| M03 Training and adaptation | Pooled speakers; JNAS vocoder | Per-corpus training | – | standard |
| M04 Use-time action | Voiced speech with EMA | Voiced articulation | – | standard |
| M05 Sensors | Nine EMA coils; four-coil subset | EMA coils on lips, jaw, tongue | – | standard |
| M06 Processing and decoding | EMA to spectrogram, Parallel WaveGAN | Parametric vocoder features (8) | 18.5% listener WER, MNGU0, EMA plus F0 [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None | No language model | – | standard |
| M08 Output | Waveform in the recorded voice | Synthesized audio | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Same-speaker 304/50 split | Within-corpus splits | – | standard |
| M12 Evaluation | MCD, PESQ, STOI, ASR CCR; A/B preference | No listener identification or transcription (5) | 18.5% listener WER, MNGU0, EMA plus F0 [[4]](#ref-4) | standard |
| M13 Device and cost | Laboratory EMA, offline | Laboratory recording | – | not applicable |

## Where the claims outrun the evidence

- The abstract says joint mel-spectrogram and deep feature loss training "can effectively improve system performance"; over S II the gains are 2.2% MCD and 3.2% CCR from one run per system, and S III adds the stage-1 spectral encoder together with the loss, so it cannot isolate the loss (§IV-C.2, Table I)<!--calc-->.
- "End-to-end" holds for inference only: every training loss is on spectrogram, mel-spectrogram or embeddings, and the pretrained vocoder receives no training signal (§III-B, §IV-A).
- The A/B test asks which output has better signal quality (§IV-A), so its 83% preference (§IV-C.3) is not intelligibility; Table I has no natural-speech reference and the engine behind the cited SpeechRecognition wrapper is unnamed (§IV-A). Three of the 8 earlier EMA or PMA synthesizers with source text had listeners identify or transcribe output (Appendix), the baseline paper with an analysis-synthesis ceiling (30.1% vs 14.3% WER) [[2]](#ref-2).
- The same three speakers are in training and test; sessions and sentence overlap are unstated (§IV-A).

## What the field needs next

- M06: the full baseline, and both systems voiced by one neural vocoder.
- M02: the deep feature ablation over several seeds, against a frozen-decoder bottleneck target as in [[6]](#ref-6).
- M12: listener transcription with an analysis-synthesis ceiling on MNGU0, comparable with [[2]](#ref-2) and [[4]](#ref-4).

## Questions for the authors

- Which recognition engine computed CCR, and what CCR does natural speech reach?
- How were the 50 test utterances per speaker chosen, and do their sentences occur in training?
- How many training runs were used per system?

## Appendix: literature search

- M06 articulography-to-speech-synthesis. Inclusion rule: studies that synthesize speech audio from measured articulatory kinematics (EMA, PMA or other magnetic tracking) and state how acoustic features become a waveform; acoustic-to-articulatory inversion, talking-head animation, text-to-speech and parameter-driven articulatory synthesizers excluded; versions counted once. Slot-filled 7,345 unique studies; pattern match 69 unique studies (all years; keyword matches, main text: parametric vocoder 40, neural vocoder 20, Griffin-Lim 1). Setting used for M02, M06 and M12 at the target's time: EMA or PMA speech synthesizers first public before 2020-08 ([concurrent] 2020-08 to 2021-08): 25 studies, 8 with source text available, 17 without. Of the 8 (confirmed, method sections): parametric vocoder 8, neural vocoder 0; direct regression of acoustic features 8, speech-latent target 0; listener identification or transcription 3. The 25 add [[3]](#ref-3) and Toda, Black and Tokuda (SSW5 2004; Speech Communication 2008, doi:10.1016/j.specom.2007.09.001) to the dated topic table and drop one text-to-speech study. Keyword check over the main text of every paper in the collection (articulography and neural-vocoder terms): 46 matches, none an EMA or PMA synthesizer first public before 2020-08; the earlier matches are inversion, ultrasound or acoustic-input studies. Cross-signal prior with the same design: [[5]](#ref-5) (2018-11). Same-group work: arXiv 2011.01691 (2020-11, [concurrent]) uses EMA in speech enhancement from acoustic input and is excluded. Read in full: [[5]](#ref-5), [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), target. Known-item recall in this review's run 0.92 (11 of 12; missed Gonzalez et al. 2017, IEEE/ACM TASLP); the topic table's own seeds 1.0.
- M02 speech-latent-target. Inclusion rule: studies that synthesize speech from a non-acoustic signal (articulography, ultrasound, video, EMG, neural recordings) and supervise the encoder with paired speech, by direct spectral regression or by matching the latent of a speech encoder or autoencoder unused at test time; acoustic-input conversion, recognition-only studies and self-generated targets excluded; versions counted once. Slot-filled 31 unique studies; pattern match 40 unique studies (all years; keyword matches, main text: direct spectral regression 10, deep feature loss 4, speech-autoencoder latent 3). EMA or PMA setting: see M06 (direct regression 8 of 8). Cross-signal context, production decoders of this topic first public before 2020-08 (confirmed): 6, of which speech-autoencoder latent 2 [[6]](#ref-6) [[7]](#ref-7), direct regression 3, unresolved 1 (no source text available); the listened-speech ECoG study [[8]](#ref-8) is counted apart. The target's 44-entry reference list (References 1-44) does not cite these latent-target studies. Read in full: [[6]](#ref-6), [[8]](#ref-8), [[7]](#ref-7), [[9]](#ref-9), target. Known-item recall in this review's run 1.0 (5 of 5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Chen, Y., Hung, K., Chuang, S., Sherman, J., Huang, W., Lu, X., et al. “EMA2S: An End-to-End Multimodal Articulatory-to-Speech System.” *2021 IEEE International Symposium on Circuits and Systems (ISCAS)*, 2021, 1-5. doi:[10.1109/ISCAS51556.2021.9401485](https://doi.org/10.1109/ISCAS51556.2021.9401485). arXiv:[2102.03786](https://arxiv.org/abs/2102.03786). Versions: arXiv v1 (7 Feb 2021) and v2 (9 Jun 2021), same text. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ema2s-an-end-to-end-multimodal-articulatory-to-speech-system) [wiki: arxiv-2102.03786](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.03786/article.md)
2. <a id="ref-2"></a>Taguchi, F., Kaburagi, T. “Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory.” *Interspeech 2018*, 2018, 2499-2503. doi:[10.21437/Interspeech.2018-999](https://doi.org/10.21437/Interspeech.2018-999). [wiki: isca-taguchi18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-taguchi18_interspeech/article.md)
3. <a id="ref-3"></a>Cao, B., Kim, M., Wang, J. R., van Santen, J., Mau, T., Wang, J. “Articulation-to-Speech Synthesis Using Articulatory Flesh Point Sensors' Orientation Information.” *Interspeech 2018*, 2018, 3152-3156. doi:[10.21437/Interspeech.2018-2484](https://doi.org/10.21437/Interspeech.2018-2484).
4. <a id="ref-4"></a>Wu, P., Watanabe, S., Goldstein, L., Black, A. W., Anumanchipalli, G. K. “Deep Speech Synthesis from Articulatory Representations.” *Interspeech 2022*, 2022, 779-783. doi:[10.21437/Interspeech.2022-10892](https://doi.org/10.21437/Interspeech.2022-10892). arXiv:[2209.06337](https://arxiv.org/abs/2209.06337). [later] [wiki: arxiv-2209.06337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.06337/article.md)
5. <a id="ref-5"></a>Angrick, M., Herff, C., Mugler, E., Tate, M. C., Slutzky, M. W., Krusienski, D. J., et al. “Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks.” *Journal of Neural Engineering*, 2019, 16(3), 036019. doi:[10.1088/1741-2552/ab0c59](https://doi.org/10.1088/1741-2552/ab0c59). Preprint bioRxiv doi:10.1101/478644, posted 27 November 2018. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-ecog-using-densely-connected-3d-convolutional-neural-networks) [wiki: doi-10.1088-1741-2552-ab0c59](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ab0c59/article.md) [wiki: pmc-6822609-3dcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6822609-3dcnn/article.md) [wiki: doi-10.1101-478644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-478644/article.md)
6. <a id="ref-6"></a>Akbari, H., Arora, H., Cao, L., Mesgarani, N. “Lip2AudSpec: Speech Reconstruction from Silent Lip Movements Video.” *2018 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 2516-2520. doi:[10.1109/ICASSP.2018.8461856](https://doi.org/10.1109/ICASSP.2018.8461856). arXiv:[1710.09798](https://arxiv.org/abs/1710.09798). Preprint arXiv:1710.09798 (October 2017). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip2audspec-speech-reconstruction-from-silent-lip-movements-video) [wiki: arxiv-1710.09798](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.09798/article.md)
7. <a id="ref-7"></a>Uttam, S., Kumar, Y., Sahrawat, D., Aggarwal, M., Shah, R. R., Mahata, D., et al. “Hush-Hush Speak: Speech Reconstruction Using Silent Videos.” *Interspeech 2019*, 2019, 136-140. doi:[10.21437/Interspeech.2019-3269](https://doi.org/10.21437/Interspeech.2019-3269). [wiki: isca-uttam19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uttam19_interspeech/article.md) [wiki: isca-uttam19-hushhush](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uttam19-hushhush/article.md)
8. <a id="ref-8"></a>Akbari, H., Khalighinejad, B., Herrero, J. L., Mehta, A. D., Mesgarani, N. “Towards reconstructing intelligible speech from the human auditory cortex.” *Scientific Reports*, 2019, 9, 874. doi:[10.1038/s41598-018-37359-z](https://doi.org/10.1038/s41598-018-37359-z). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-reconstructing-intelligible-speech-from-the-human-auditory-cortex) [wiki: doi-10.1038-s41598-018-37359-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-018-37359-z/article.md)
9. <a id="ref-9"></a>Wu, P., Yu, B., Scheck, K., Black, A. W., Krishnapriyan, A. S., Chen, I. Y., et al. “Deep Speech Synthesis from Multimodal Articulatory Representations.” *arXiv preprint*, 2024. arXiv:[2412.13387](https://arxiv.org/abs/2412.13387). [later] [wiki: arxiv-2412.13387](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.13387/article.md)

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
- [`components/M02/speech-latent-target.csv`](../../components/M02/speech-latent-target.csv): M02 topic "speech-latent-target", every candidate paper with its decision (31 slot-filled, 40 pattern match, usual design in 10, 4 read in full)
- [`components/M06/articulography-to-speech-synthesis.csv`](../../components/M06/articulography-to-speech-synthesis.csv): M06 topic "articulography-to-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 69 pattern match, usual design in 40, 3 read in full)
- [`components/M12/listener-intelligibility-test.csv`](../../components/M12/listener-intelligibility-test.csv): M12 topic "listener-intelligibility-test", every candidate paper with its decision (6960 slot-filled, 37 pattern match, usual design in 15, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/) (2021). Tattoo-like electrodes and 10-h wear tests are standard; 92.64% on 110 words is tenfold CV, no participant count or held-out session (evaluation, behind); all-weather rests on 4-8 word subsets.
- [Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication](../decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication/) (2021). Metric-learning decoder and word addition are standard: the authors' 2020 Siamese+k-NN did the former, cited work the latter; the spectral input's own effect is unquantified.
- [Decoding Imagined Speech From EEG Using Transfer Learning](../decoding-imagined-speech-from-eeg-using-transfer-learning/) (2021). Cross-channel and coherence input, ImageNet weights (MEG) and trial windows all preceded it; none is isolated. Comparator rows are mistranscribed; the grouped re-analysis shows short vs long only.
- [High-performance brain-to-text communication via handwriting](../high-performance-brain-to-text-communication-via-handwriting/) (2021). Attempted handwriting is a new text-entry action, shown in one participant; label timing and decoder are standard and untested against alternatives.
- [Neuroprosthesis for decoding speech in a paralyzed person with anarthria](../neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria/) (2021). Sentence decoding from a person who cannot speak holds for 50 words and one participant; the decoder is standard for 2021, and an LM restricted to the test vocabulary drives the gain.
- [Re-synchronization Using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition](../re-synchronization-using-the-hand-preceding-model-for-multi-modal-fusion-in-automatic-continuous-cue/) (2021). Level with the best earlier French cued speech system (72.67% vs 73.3% phoneme correctness) once hand positions are automatic; the 76.6% headline needs manually annotated hand positions.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

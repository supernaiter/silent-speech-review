# CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition

Ana-Luiza Rusnac, Ovidiu Grigore. Sensors 22(13):4679, 2022 (online 21 June 2022). [doi:10.3390/s22134679](https://doi.org/10.3390/s22134679)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Prompt shown and heard, 5-s imagery | Cued imagery trials |  | ● Standard (Dataset protocol.) |
| M02 Teacher signal | Class labels | Class labels |  | ● Standard (–) |
| M03 Train / calibrate | One CNN on 8 pooled subjects | Per-subject or pooled training |  | ● Standard (New users need fine-tuning (Sec. 6).) |
| M04 Use-time act | Cued imagery, 7 phonemes, 4 words | Cued imagined speech |  | ● Standard (KARA ONE task.) |
| M05 Sensing | 62 channels, 1 kHz, 60-Hz notch only | 1-50 Hz band-pass (Table 1) |  | ● Standard (High frequencies kept.) |
| M06 Decoding | Spectral cross-covariance, 0.25-s windows, 2-layer CNN | Per-channel features among 71 earlier decoders | 61 of 61 | ● Standard (Coherence images into a CNN existed [@panachakel2021decoding].) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed set.) |
| M08 Output | Class label | Class label |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Cued prompt identity | Cued prompt identity |  | ● Standard (–) |
| M12 Evaluation | Windows of each recording split 50/50 | Whole test trials out of training among 10 earlier decoders | 6 of 6 | ▼ Behind (Seen recordings in test.) |
| M13 Hardware & limits | Offline; 1.8 ms on a laptop CPU | Offline |  | – Not applicable (No device built.) |

</details>

## Verdict

At publication the headline, 37.58% on the 11 KARA ONE prompts for eight pooled subjects (Table 5) [[1]](#ref-1), sat 15.8 points below the 53.36% Saha et al. reported on whole held-out recordings (14 subjects pooled, phonological-category stage) [[2]](#ref-2) and 19.6 points below the 57.15% of Panachakel et al. on whole held-out trials (within participant, 8 participants) [[3]](#ref-3)<!--calc-->; no later 11-prompt result on whole held-out trials exceeds it (a [later] one reports 25.91% [[4]](#ref-4)); higher later figures use labelled test-subject trials (Appendix). The changed component, the decoder input (M06), is standard: 10 of 71 earlier decoders fed a channel-pair matrix, three in the frequency domain, including coherence images into ResNet-50 [[5]](#ref-5) (Appendix). Evaluation (M12) is behind: windows of each recording are split at random between training and test (Sec. 3.2), so neighbouring windows sit on both sides, whereas 6 of 10 earlier KARA ONE decoders keep every test trial out of training (Appendix); the claimed gains over 28%, over 20.80% and over the authors' own 24.19% (Sec. 6) are not shown. The firmest result, a 16-point gain of frequency- over time-domain covariance on identical splits (Tables 4, 5), is not separated from the unfiltered high band (Sec. 3.1).

## Against the field, component by component

### M06 Decoder input: cross-covariance of channel spectra into a small CNN

**Usual approach:** 61 of 71 earlier imagined-speech decoders feed per-channel features; 7 feed time-domain covariance or cross-correlation (on KARA ONE: [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7)) and 3 a frequency-domain channel-pair measure, coherence in two [[8]](#ref-8), [[5]](#ref-5) (Appendix). The target moves Saha et al.'s cross-covariance to FFT spectra of 0.25-s windows, a 62 x 62 input to a two-layer CNN (Sec. 3.2).

**State of the art:** 57.15% on whole held-out trials (2019), from per-channel wavelet features [[3]](#ref-3), 19.6 points above the target under a stricter test<!--calc-->.

Panachakel and Ganesan already arrange "mean phase coherence and magnitude-squared coherence" between channels by alpha, beta and gamma band into an image for ResNet-50 [[5]](#ref-5), nine months before the target, uncited. Within the paper the comparison is label-matched: 37.58% against 21.40% for the best time-domain network (Tables 4, 5), +16.2 points or +76% relative<!--calc-->. The offered cause, removal of propagation "delays" (Sec. 5.1), is untested, and a rival is open: only a 60-Hz notch was applied (Sec. 3.1), unlike the 1-50 Hz band-pass in four of six earlier rows of Table 1, and at the corpus's 1-kHz rate a 0.25-s window gives 4-Hz bins, 113 of 125 of them above 50 Hz<!--calc-->, so a covariance over bins is weighted toward the band where muscle activity lies. The window result (37.58% at 0.25 s, 29.80% at 1 s, Table 5) is confounded by the split: 16 windows per segment against 4 means more neighbours in training<!--calc-->. Verdict: standard.

### M12 Evaluation: windows of one recording on both sides of the split

**Usual approach:** 6 of 10 earlier KARA ONE decoders keep every test trial out of training, by held-out subjects [[9]](#ref-9), whole-recording splits [[6]](#ref-6), [[2]](#ref-2) or whole-trial folds [[3]](#ref-3), [[7]](#ref-7); 4 do not state the unit (Appendix). The target sends half the windows of every recording to test at random (Sec. 3.2).

**State of the art:** 57.15% on whole held-out trials (2019) [[3]](#ref-3); on held-out subjects 35.82% (2020, 10 channels, spoken-phase EEG in training) [[9]](#ref-9), 1.8 points below the target, whose test is easier<!--calc-->.

Panachakel et al. warn of "high spurious accuracy due to data leakage" when test-trial data enter training (Sec. V) [[3]](#ref-3). The authors themselves recount that repetition "accidentally creates temporal correlation in EEG signals" (Sec. 2), and each 4-s segment holds several repetitions (Sec. 4.3). This undoes two named conclusions: the gain over Saha et al.'s 28% sets seen recordings against 28.08% on whole held-out recordings (Sec. 3.2, Table 5) [[2]](#ref-2), and the "significant improvement" over 20.80% and the authors' own 24.19% (Table 1) crosses splits untested. Sun and Qin's 41.5% (Table 1) also exceeds the target but uses spoken-phase EEG (Sec. 2). Verdict: behind (best comparable works).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompt shown and heard, 5-s imagery | Cued imagery trials | – | standard |
| M02 Training-only supervision | Class labels | Class labels | – | standard |
| M03 Training and adaptation | One CNN on 8 pooled subjects | Per-subject or pooled training | – | standard |
| M04 Use-time action | Cued imagery, 7 phonemes, 4 words | Cued imagined speech | – | standard |
| M05 Sensors | 62 channels, 1 kHz, 60-Hz notch only | 1-50 Hz band-pass (Table 1) | – | standard |
| M06 Processing and decoding | Spectral cross-covariance, 0.25-s windows, 2-layer CNN | Per-channel features among 71 earlier decoders (61) | 57.15%, whole held-out trials [[3]](#ref-3) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Class label | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cued prompt identity | Cued prompt identity | – | standard |
| M12 Evaluation | Windows of each recording split 50/50 | Whole test trials out of training among 10 earlier decoders (6) | 57.15%, whole held-out trials [[3]](#ref-3) | behind |
| M13 Device and cost | Offline; 1.8 ms on a laptop CPU | Offline | – | not applicable |

## Where the claims outrun the evidence

- Table 3 is captioned 0.5 s, yet its ReLU column equals the 0.25-s column of Table 5 (0.3465 for C64/D64; Table 5 gives 0.3243 at 0.5 s); Table 6 is captioned 0.5 s and headed 0.25 s.
- The headline is 37.06% in Table 1 and 0.3758 in Table 5; Sec. 4.2 names a three-layer network best, Table 5 a two-layer one.
- Sec. 4.5 says kappa fell to "approximately 0.7"; Table 7 gives 0.3132 and 0.1349.
- The headline is the best of 9 architectures, 3 windows, 3 spectrum smoothings and 2 activations, all scored on the test windows (Tables 3-6), with no stated role for the validation split (Sec. 3.3).
- The "subject's shared system" holds out no subject, as the authors concede (Sec. 6). No chance level is given (class priors 0.083 to 0.095, Sec. 4).

## What the field needs next

- M12: the same networks with each recording, and each subject, wholly on one side, reported beside 57.15% [[3]](#ref-3) and 35.82% [[9]](#ref-9).
- M06: full-band against 1-50 Hz covariance, and covariance against band-wise coherence, on identical whole-trial folds, with a muscle-artifact control.

## Questions for the authors

- Were all windows of one recording kept in one fold, what was k, and which data selected the architecture?
- What do the best network and features reach with whole recordings, or subjects, held out?
- Does the frequency-domain gain survive a 1-50 Hz band-pass?

## Appendix: literature search

**M06 imagined-speech-eeg-connectivity-feature-decoder.** Inclusion rule: decoders of imagined, covert, inner or silent speech from human electrophysiological recordings first public before 2021-12 (target first public 2022-06; [concurrent] 2021-12 to 2022-12): the 58-study population carried from this topic table's entry for Panachakel and Ganesan 2021 (prior before 2021-03), its decoders first public 2021-03 to 2021-11, and every decoder the target cites. Design compared: a cross-channel estimator (covariance, cross-correlation or coherence between channels) as decoder input, by time or frequency domain, against per-channel features. Connectivity used only for analysis or in related work, and covariance inside CSP, count as per-channel; reviews, overt-only, perception-only, cursor and P300 systems excluded; versions once. Counts: slot-filled 7,345 unique studies; keyword matches 21 unique studies. Target-time population: 71 prior unique studies, 0 unclassified (58 carried, 9 added from 2021-03 to 2021-11, 3 cited decoders without source text labelled from the target's Table 1 and Sec. 2: Wester 2006, Sun and Qin 2016, Rusnac and Grigore 2020; Bakhshali et al. 2020, Biomed. Signal Process. Control 59:101899, outside the collection, labelled from its title). Usual design: per-channel features, 61 of 71 (confirmed); cross-channel input 10 of 71: time-domain covariance or cross-correlation 7 (Nguyen 2017, Qureshi 2018, Saha and Fels 2019, Saha et al. 2019 twice, Singh and Gumaste 2019 and 2020), frequency-domain channel-pair measures 3 (Chengaiyan 2020 and Panachakel and Ganesan 2021, coherence; Bakhshali et al. 2020, correntropy spectral density). Excluded: Proix et al. 2022 [concurrent], overt-speech and spelling systems the target cites. Read in full: [[5]](#ref-5), [[2]](#ref-2); state of the art [[3]](#ref-3), [[4]](#ref-4). Known-item recall 1.0 (4 of 4 decoders the target cites with source text in the collection).

**M12 kara-one-imagined-speech-cross-subject-test.** Inclusion rule: decoders that classify imagined speech from the KARA ONE EEG corpus, first public before 2021-12: this topic table's candidates plus the KARA ONE decoders the target cites without source text (Sun and Qin 2016, Cooney et al. 2018, Rusnac and Grigore 2020). Design compared: every test trial absent from training (held-out subjects, or folds over whole trials) against segments of one trial on both sides; a split given only as random or k-fold without its unit is "split unit not stated". Studies that only cite or compare with KARA ONE excluded (Clayton et al. 2020, FEIS corpus; Panachakel et al. 2020, ASU corpus); versions merged. Counts: slot-filled 6,960 unique studies; keyword matches 16 unique studies. Target-time population: 10 prior unique studies. Every test trial out of training 6 of 10 (confirmed): held-out subjects only 2 (Zhao and Rudzicz 2015 as described by Saha et al., Sharon and Murthy 2020), whole-recording 80/10/10 splits with held-out-subject comparisons 2 (Saha et al. 2019 twice), whole-trial folds 2 (Panachakel et al. 2019, Singh and Gumaste 2020); segments of one trial on both sides 0; split unit not stated 4 (Sun and Qin 2016, "leave-one-out" per the target's Table 1; Cooney et al. 2018; a 2020 feature-selection study; Rusnac and Grigore 2020). Later screen (after 2022-12, from the same topic table): 13 later KARA ONE decoders; the 11-prompt result on whole held-out trials with source text is 25.91% (STCCA 2025, within subject, six subjects); 93.84% (TeleProNet 2025) and Hernandez-Galvan 2023 use labelled trials of the test subject, without source text in the collection; 5 not classified for the split. Read in full: [[3]](#ref-3), [[9]](#ref-9), [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7); state of the art [[4]](#ref-4) [later]. Known-item recall 1.0 (2 of 2 KARA ONE decoders the target cites with source text in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Rusnac, A., Grigore, O. “CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition.” *Sensors*, 2022, 22(13), 4679. doi:[10.3390/s22134679](https://doi.org/10.3390/s22134679). Target; published online 21 June 2022. [wiki: pmc-9268757-eeg-cnn-imagined](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9268757-eeg-cnn-imagined/article.md)
2. <a id="ref-2"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Interspeech 2019*, 2019, 141–145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; cited by the target as [12]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
3. <a id="ref-3"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “Decoding Imagined Speech using Wavelet Features and Deep Neural Networks.” *2019 IEEE 16th India Council International Conference (INDICON)*, 2019, 1–4. doi:[10.1109/INDICON47234.2019.9028925](https://doi.org/10.1109/INDICON47234.2019.9028925). arXiv:[2003.10433](https://arxiv.org/abs/2003.10433). Prior; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks) [wiki: arxiv-2003.10433](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.10433/article.md)
4. <a id="ref-4"></a>Dong, L., Shao, H., Zhang, L., Li, L. “STCCA: Spatial-Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition.” *Sensors*, 2025, 25(21), 6541. doi:[10.3390/s25216541](https://doi.org/10.3390/s25216541). Later; KARA ONE 11 classes, within-subject five-fold over whole trials. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stcca-spatial-temporal-coupled-cross-attention-through-hierarchical-network-for-eeg-based-speech-recognition) [wiki: pmc-12610093-stcca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12610093-stcca/article.md) [wiki: doi-10.3390-s25216541](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25216541/article.md)
5. <a id="ref-5"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9, 135371–135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Prior; coherence images into ResNet-50; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-using-transfer-learning) [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
6. <a id="ref-6"></a>Saha, P., Fels, S., Abdul-Mageed, M. “Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts.” *2019 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019, 2762–2766. doi:[10.1109/ICASSP.2019.8682330](https://doi.org/10.1109/ICASSP.2019.8682330). arXiv:[1904.04358](https://arxiv.org/abs/1904.04358). Prior; cited by the target as [9]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-learning-the-eeg-manifold-for-phonological-categorization-from-active-thoughts) [wiki: arxiv-1904.04358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04358/article.md)
7. <a id="ref-7"></a>Singh, A., Gumaste, A. “Interpreting Imagined Speech Waves with Machine Learning techniques.” *arXiv*, 2020. arXiv:[2010.03360](https://arxiv.org/abs/2010.03360). Prior; not cited by the target. [wiki: arxiv-2010.03360](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.03360/article.md)
8. <a id="ref-8"></a>Chengaiyan, S., Retnapandian, A. S., Anandan, K. “Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals.” *Cognitive Neurodynamics*, 2020, 14, 1–19. doi:[10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5). Prior; band-wise coherence features; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/identification-of-vowels-in-consonant-vowel-consonant-words-from-speech-imagery-based-eeg-signals) [wiki: pmc-6974026-vowelcvc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6974026-vowelcvc/article.md)
9. <a id="ref-9"></a>Sharon, R. A., Murthy, H. A. “Correlation based Multi-phasal models for improved imagined speech EEG recognition.” *Workshop on Speech, Music and Mind (SMM 2020)*, 2020, 21–25. doi:[10.21437/SMM.2020-5](https://doi.org/10.21437/SMM.2020-5). arXiv:[2011.02195](https://arxiv.org/abs/2011.02195). Prior; not cited by the target. [wiki: arxiv-2011.02195](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.02195/article.md)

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
- [`components/M06/imagined-speech-eeg-connectivity-feature-decoder.csv`](../../components/M06/imagined-speech-eeg-connectivity-feature-decoder.csv): M06 topic "imagined-speech-eeg-connectivity-feature-decoder", every candidate paper with its decision (7345 slot-filled, 21 pattern match, usual design in 3, 1 read in full)
- [`components/M12/kara-one-imagined-speech-cross-subject-test.csv`](../../components/M12/kara-one-imagined-speech-cross-subject-test.csv): M12 topic "kara-one-imagined-speech-cross-subject-test", every candidate paper with its decision (6960 slot-filled, 16 pattern match, usual design in 6, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human](../decoding-grasp-and-speech-signals-from-the-cortical-grasp-circuit-in-a-tetraplegic-human/) (2022). First word classification from single neurons in the supramarginal gyrus (about 90% and 76% over two five-word sets), but the words were spoken aloud with no acoustic or silent control.
- [EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech](../eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech/) (2022). Self-attention standard: no attention-free baseline. Channel subset standard: 4 of 33 priors. Evaluation behind: 11.11% chance for 13 classes, no spread.
- [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/) (2022). Silent NATO code-word spelling, closed-lexicon beam search and a hand-squeeze stop are standard; one participant, and >9,000 words only offline.
- [Imagined speech can be decoded from low- and cross-frequency intracranial EEG features](../imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features/) (2022). Adds low-frequency power (precedent: Pei 2011, Ikeda 2014) and phase-amplitude coupling (new) to imagined-speech ECoG decoding; CFC effect unshown: 12 of 144 uncorrected tests.
- [Inner speech recognition through electroencephalographic signals](../inner-speech-recognition-through-electroencephalographic-signals/) (2022). Decoding standard: LSTM decoders predate it (3 read; recurrent terms in up to 15 of 55 priors). Evaluation standard; four-class trial counts exceed the inner-speech trials.
- [Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques](../neural-decoding-of-imagined-speech-from-eeg-signals-using-the-fusion-of-graph-signal-processing-and-g/) (2022). Level with, not above, the earlier 51.90% on the same four imagined-speech classes (50.10%); first graph Fourier and learned-graph features, but no ablation shows they add accuracy.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

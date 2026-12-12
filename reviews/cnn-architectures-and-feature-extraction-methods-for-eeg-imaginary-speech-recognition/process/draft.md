# CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition

Ana-Luiza Rusnac, Ovidiu Grigore. Sensors 22(13):4679, 2022 (online 21 June 2022). [doi:10.3390/s22134679](https://doi.org/10.3390/s22134679)

## Verdict

At publication the headline, 37.58% on the 11 KARA ONE prompts for eight pooled subjects (Table 5) [[1]](#ref-1), sat 15.8 points below the 53.36% Saha et al. reported for a pooled model on whole held-out recordings [[2]](#ref-2) and 19.6 points below the 57.15% Panachakel et al. reported on whole held-out trials [[3]](#ref-3)<!--calc-->; today 57.15% is still the highest whole-trial figure (Appendix), and a [later] decoder reports 25.91% [[4]](#ref-4). The changed component, the decoder input (M06), is standard: 9 of 70 earlier decoders fed a channel-pair matrix, two in the frequency domain, including coherence images into ResNet-50 [[5]](#ref-5) (Appendix). Evaluation (M12) is behind: adjacent windows of one recording go to both training and test (Sec. 3.2), whereas 6 of 10 earlier KARA ONE decoders keep every test trial out of training (Appendix), so the claimed gains over 28%, 20.80% and 24.19% (Sec. 6) are not shown. The firmest result is internal, a 16-point gain of frequency- over time-domain covariance on identical splits (Tables 4, 5), but nothing separates it from the unfiltered high-frequency band the authors kept (Sec. 5).

## Against the field, component by component

### M06 Decoder input: cross-covariance of channel spectra into a small CNN

**Usual approach:** 61 of 70 earlier imagined-speech decoders feed per-channel features; 7 feed time-domain covariance or cross-correlation (on KARA ONE: [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7)) and 2 frequency-domain coherence [[8]](#ref-8), [[5]](#ref-5) (Appendix). The target moves Saha et al.'s channel cross-covariance to FFT spectra of 0.25-s windows, a 62 x 62 input to a two-layer CNN (Sec. 3.2).

**State of the art:** 57.15% on whole held-out trials (2019), from per-channel wavelet features [[3]](#ref-3), 19.6 points above the target under a stricter test<!--calc-->; it still stands.

Panachakel and Ganesan already arrange "mean phase coherence and magnitude-squared coherence" between channels into an image whose dimensions "correspond to the alpha, beta and gamma EEG frequency bands" for ResNet-50 [[5]](#ref-5), nine months before the target, uncited. Within the paper the comparison is label-matched: 37.58% against 21.40% for the best time-domain network (Tables 4, 5), +16.2 points or +76% relative<!--calc-->. The offered cause, removal of propagation "delays" (Sec. 5.1), is untested, and a rival is open: only a 60-Hz notch was applied (Sec. 3.1), unlike the 1-50 Hz band-pass of earlier KARA ONE work (Table 1), so muscle activity during imagery can drive a full-band spectral covariance<!--calc-->. The window result (37.58% at 0.25 s, 29.80% at 1 s, Table 5) is confounded by the split: 16 windows per segment against 4 put more neighbours of each test window into training<!--calc-->. Verdict: standard.

### M12 Evaluation: windows of one recording on both sides of the split

**Usual approach:** 6 of 10 earlier KARA ONE decoders keep every test trial out of training, 4 by held-out subjects [[6]](#ref-6), [[2]](#ref-2), [[9]](#ref-9) and 2 by whole-trial folds [[3]](#ref-3), [[7]](#ref-7); 4 do not state the unit (Appendix). The target sends half the windows of every recording to test at random (Sec. 3.2).

**State of the art:** 57.15% on whole held-out trials (2019) [[3]](#ref-3) and 35.82% on held-out subjects (2020) [[9]](#ref-9); the target is 1.8 points above the latter under an easier test<!--calc-->.

Panachakel et al. warn that test-trial data in training "can lead to high spurious accuracy due to data leakage" (Sec. V) [[3]](#ref-3). The authors themselves recount that repetition "accidentally creates temporal correlation in EEG signals" (Sec. 2), and each 4-s segment holds several repetitions (Sec. 4.3), yet neighbouring windows of one segment land on both sides. This undoes two named conclusions: the gain over Saha et al.'s 28% sets seen recordings against 28.08% on whole held-out recordings (Sec. 3.2, Table 5) [[2]](#ref-2), and the "significant improvement" over 20.80% and 24.19% crosses splits with no significance test. Verdict: behind, against the best comparable works.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | KARA ONE: prompt shown and heard, 5-s imagery | Cued imagery trials | – | standard |
| M02 Training-only supervision | Class labels | Class labels | – | standard |
| M03 Training and adaptation | One CNN on 8 pooled subjects | Per-subject or pooled training | – | standard |
| M04 Use-time action | Cued imagery, 7 phonemes, 4 words | Cued imagined speech | – | standard |
| M05 Sensors | 62 channels, 1 kHz, 60-Hz notch only | 1-50 Hz band-pass (Table 1) | – | standard |
| M06 Processing and decoding | Spectral cross-covariance, 0.25-s windows, 2-layer CNN | Per-channel features among 70 earlier decoders (61) | 57.15%, whole held-out trials [[3]](#ref-3) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Class label | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cued prompt identity | Cued prompt identity | – | standard |
| M12 Evaluation | Windows of each recording split 50/50 | Whole test trials out of training among 10 earlier KARA ONE decoders (6) | 35.82%, held-out subjects [[9]](#ref-9) | behind |
| M13 Device and cost | Offline; 1.8 ms on a laptop CPU | Offline | – | not applicable |

## Where the claims outrun the evidence

- Table 3 is captioned 0.5 s, yet its ReLU column equals the 0.25-s column of Table 5 (0.3465 for C64/D64; Table 5 gives 0.3243 at 0.5 s); Table 6 is captioned 0.5 s and headed 0.25 s.
- The headline is 37.06% in Table 1 and 0.3758 in Table 5; Sec. 4.2 names a three-layer network best, Table 5 a two-layer one.
- Sec. 4.5 says kappa "dropped to a value of approximately 0.7"; Table 7 gives 0.3132 and 0.1349.
- Sec. 3.1 keeps 624 signals, Sec. 4 counts 993 samples, and 624 recordings give 9,984 windows of 0.25 s<!--calc-->.
- The "subject's shared system" holds out no subject; the authors state that new users need new data and fine-tuning (Sec. 6). No chance level is given (class priors 0.083 to 0.095, Sec. 4).

## What the field needs next

- M12: the same networks with each recording, and each subject, wholly on one side, reported beside 57.15% [[3]](#ref-3) and 35.82% [[9]](#ref-9).
- M06: full-band against 1-50 Hz covariance, and covariance against band-wise coherence, on identical whole-trial folds.
- M05: a muscle-artifact control whenever frequencies above 50 Hz are kept.

## Questions for the authors

- Were all windows of one recording kept in one fold, and what was k?
- What do the best network and features reach with whole recordings, or subjects, held out?
- Does the frequency-domain gain survive a 1-50 Hz band-pass?

## Appendix: literature search

**M06 imagined-speech-eeg-connectivity-feature-decoder.** Inclusion rule: decoders of imagined, covert, inner or silent speech from human electrophysiological recordings first public before 2021-12 (target first public 2022-06; [concurrent] 2021-12 to 2022-12): the 58-study population carried from this topic table's entry for Panachakel and Ganesan 2021 (prior before 2021-03), its decoders first public 2021-03 to 2021-11, and every decoder the target cites. Design compared: a cross-channel estimator (covariance, cross-correlation or coherence between channels) as decoder input, by time or frequency domain, against per-channel features. Connectivity used only for analysis or in related work, and covariance inside CSP, count as per-channel; reviews, overt-only, perception-only, cursor and P300 systems excluded; versions once. Counts: slot-filled 7,345 unique studies; keyword matches 21 unique studies. Target-time population: 70 prior unique studies, 0 unclassified (58 carried, 9 added from 2021-03 to 2021-11, 3 cited decoders without source text labelled from the target's Table 1 and Sec. 2: Wester 2006, Sun and Qin 2016, Rusnac and Grigore 2020). Usual design: per-channel features, 61 of 70 (confirmed); cross-channel input 9 of 70: time-domain covariance or cross-correlation 7 (Nguyen 2017, Qureshi 2018, Saha and Fels 2019, Saha et al. 2019 twice, Singh and Gumaste 2019 and 2020), frequency-domain coherence 2 (Chengaiyan 2020, Panachakel and Ganesan 2021). Excluded: Proix et al. 2022 [concurrent], overt-speech and spelling systems the target cites. Read in full: [[5]](#ref-5), [[2]](#ref-2); state of the art [[3]](#ref-3), [[4]](#ref-4). Known-item recall 1.0 (4 of 4 decoders the target cites with source text in the collection).

**M12 kara-one-imagined-speech-cross-subject-test.** Inclusion rule: decoders that classify imagined speech from the KARA ONE EEG corpus, first public before 2021-12: this topic table's candidates plus the KARA ONE decoders the target cites without source text (Sun and Qin 2016, Cooney et al. 2018, Rusnac and Grigore 2020). Design compared: every test trial absent from training (held-out subjects, or folds over whole trials) against segments of one trial on both sides; a split given only as random or k-fold without its unit is "split unit not stated". Studies that only cite or compare with KARA ONE excluded (Clayton et al. 2020, FEIS corpus; Panachakel et al. 2020, ASU corpus); versions merged. Counts: slot-filled 6,960 unique studies; keyword matches 16 unique studies. Target-time population: 10 prior unique studies. Every test trial out of training 6 of 10 (confirmed): held-out subjects 4 (Zhao and Rudzicz 2015 as described by Saha et al., Saha et al. 2019 twice, Sharon and Murthy 2020), whole-trial folds 2 (Panachakel et al. 2019, Singh and Gumaste 2020); segments of one trial on both sides 0; split unit not stated 4 (Sun and Qin 2016, Cooney et al. 2018, a 2020 feature-selection study, Rusnac and Grigore 2020). Read in full: [[3]](#ref-3), [[9]](#ref-9), [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7); state of the art [[4]](#ref-4) [later]. Known-item recall 1.0 (2 of 2 KARA ONE decoders the target cites with source text in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [cnn-architectures-and-feature-extraction-methods-for-eeg-imaginary-speech-recognition.bib](cnn-architectures-and-feature-extraction-methods-for-eeg-imaginary-speech-recognition.bib).

1. <a id="ref-1"></a>Rusnac, A., Grigore, O. “CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition.” *Sensors*, 2022, 22(13), 4679. doi:[10.3390/s22134679](https://doi.org/10.3390/s22134679). Target; published online 21 June 2022. [wiki: pmc-9268757-eeg-cnn-imagined](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9268757-eeg-cnn-imagined/article.md)
2. <a id="ref-2"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Interspeech 2019*, 2019, 141–145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; cited by the target as [12]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
3. <a id="ref-3"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “Decoding Imagined Speech using Wavelet Features and Deep Neural Networks.” *2019 IEEE 16th India Council International Conference (INDICON)*, 2019, 1–4. doi:[10.1109/INDICON47234.2019.9028925](https://doi.org/10.1109/INDICON47234.2019.9028925). arXiv:[2003.10433](https://arxiv.org/abs/2003.10433). Prior; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks) [wiki: arxiv-2003.10433](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.10433/article.md)
4. <a id="ref-4"></a>Dong, L., Shao, H., Zhang, L., Li, L. “STCCA: Spatial-Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition.” *Sensors*, 2025, 25(21), 6541. doi:[10.3390/s25216541](https://doi.org/10.3390/s25216541). Later; KARA ONE 11 classes, within-subject five-fold over whole trials. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stcca-spatial-temporal-coupled-cross-attention-through-hierarchical-network-for-eeg-based-speech-recognition) [wiki: pmc-12610093-stcca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12610093-stcca/article.md) [wiki: doi-10.3390-s25216541](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25216541/article.md)
5. <a id="ref-5"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9, 135371–135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Prior; coherence images into ResNet-50; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-using-transfer-learning) [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
6. <a id="ref-6"></a>Saha, P., Fels, S., Abdul-Mageed, M. “Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts.” *2019 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019, 2762–2766. doi:[10.1109/ICASSP.2019.8682330](https://doi.org/10.1109/ICASSP.2019.8682330). arXiv:[1904.04358](https://arxiv.org/abs/1904.04358). Prior; cited by the target as [9]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-learning-the-eeg-manifold-for-phonological-categorization-from-active-thoughts) [wiki: arxiv-1904.04358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04358/article.md)
7. <a id="ref-7"></a>Singh, A., Gumaste, A. “Interpreting Imagined Speech Waves with Machine Learning techniques.” *arXiv*, 2020. arXiv:[2010.03360](https://arxiv.org/abs/2010.03360). Prior; not cited by the target. [wiki: arxiv-2010.03360](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.03360/article.md)
8. <a id="ref-8"></a>Chengaiyan, S., Retnapandian, A. S., Anandan, K. “Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals.” *Cognitive Neurodynamics*, 2020, 14, 1–19. doi:[10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5). Prior; band-wise coherence features; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/identification-of-vowels-in-consonant-vowel-consonant-words-from-speech-imagery-based-eeg-signals) [wiki: pmc-6974026-vowelcvc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6974026-vowelcvc/article.md)
9. <a id="ref-9"></a>Sharon, R. A., Murthy, H. A. “Correlation based Multi-phasal models for improved imagined speech EEG recognition.” *Workshop on Speech, Music and Mind (SMM 2020)*, 2020, 21–25. doi:[10.21437/SMM.2020-5](https://doi.org/10.21437/SMM.2020-5). arXiv:[2011.02195](https://arxiv.org/abs/2011.02195). Prior; not cited by the target. [wiki: arxiv-2011.02195](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.02195/article.md)

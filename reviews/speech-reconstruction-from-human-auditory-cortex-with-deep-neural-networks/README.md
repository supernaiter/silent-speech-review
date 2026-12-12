# Speech Reconstruction from Human Auditory Cortex with Deep Neural Networks

Minda Yang, Sameer A. Sheth, Catherine A. Schevon, Guy M. McKhann II, Nima Mesgarani. Proc. Interspeech 2015, pp. 1121–1125. DOI [10.21437/Interspeech.2015-294](https://doi.org/10.21437/Interspeech.2015-294)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive listening to about 10 min of speech per speaker | Passive listening in clinical sessions |  | ● Standard (Same task at training and test.) |
| M02 Teacher signal | Heard spectrogram as target | Paired stimulus target |  | ● Standard (No external speech data.) |
| M03 Train / calibrate | Cross-validated fit; network pre-trained as stacked RBMs, early stopping | Per-dataset fit with held-out data |  | ● Standard (Folds and partition unit not stated.) |
| M04 Use-time act | Passive listening to words and sentences | Listening to presented speech |  | ● Standard (No production or imagery condition.) |
| M05 Sensing | Subdural ECoG, 2 patients, 13 electrodes, high gamma | Clinical ECoG, high gamma |  | ● Standard (Pooling across patients not stated; selection by t-test.) |
| M06 Decoding | Three-layer sigmoid network (64 units per layer) to the spectrogram, against a linear decoder on the same input | Linear decoder to spectrogram or envelope (3 of 3 earlier, searched population) | 3 of 3 | ▲ Ahead (First network decoder for heard speech; gain repeated later.) |
| M07 Runtime aids | None | No language model |  | ● Standard (Spectrogram output only.) |
| M08 Output | Spectrogram; no audio | Spectrogram |  | ● Standard (No waveform or intelligibility.) |
| M09 Confirmation | None (offline) | Offline study |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Offline study |  | – Not applicable (Offline study.) |
| M11 Eval reference | Presented stimulus; forced-aligned phones | Presented stimulus |  | ● Standard (Repeat averaging not stated.) |
| M12 Evaluation | Spectrogram correlation per sentence; phone and modulation correlations | Correlation |  | ● Standard (Sentence-level statistics; no repeated runs reported per depth.) |
| M13 Hardware & limits | Offline clinical recording | Offline clinical recording |  | ● Standard (Prosthetic use claimed, not tested.) |

</details>

## Verdict

At publication this paper [[1]](#ref-1) gave the first network decoder for reconstructing heard speech from intracranial recordings: on the same data it raised sentence-level spectrogram correlation from 0.58 with a linear decoder to 0.69, a matched gain; the closest earlier figure, 0.60 [[2]](#ref-2), came from another corpus, 83 to 102 electrodes per subject and output filtering, so it does not rank; today it is superseded by listener-scored network decoders (71.6% of words recognized [[3]](#ref-3)), and no later study reports its correlation on a matched protocol. The decoder (M06) is ahead by design, because all 3 earlier heard-speech acoustic decoders in the searched population are linear (Appendix), and the same laboratory later repeated the network-over-linear gain with listeners [[4]](#ref-4). The evidence behind it is thin: 13 electrodes from two patients with no per-patient result, statistics over sentences, and folds left unspecified (Sec. 2.3). The claims that depth acts as a regularizer and that the method improves prostheses go beyond what was measured.

## Against the field, component by component

### M06 Decoder: nonlinear network against linear reconstruction

**Usual approach:** All 3 earlier decoders of heard-speech acoustics from human neural recordings in the searched population are linear (Appendix): normalized reverse correlation to the spectrogram [[2]](#ref-2), regularized linear regression [[5]](#ref-5) and linear envelope reconstruction from EEG [[6]](#ref-6). Pasley et al. made the target nonlinear (modulation energy), not the mapping [[5]](#ref-5). This paper keeps the spectrogram target and the 250 ms high-gamma input and swaps only the mapping for a three-layer sigmoid network.

**State of the art:** Heard-speech decoders now map into vocoder or pre-trained speech-model spaces and are scored by listeners: 71.6% of words recognized from ECoG in nine participants hearing TIMIT sentences [[3]](#ref-3) (2024). The same laboratory repeated this paper's comparison with listeners, 68.5% digit recognition for network decoders against 47.5% for linear regression [[4]](#ref-4). No later study reports this paper's correlation protocol.

Both decoders see the same data and window and minimize the same squared error, and the linear filter is regularized on a validation set (Sec. 2.3; Fig. 1). The gain is 0.11 in correlation, 19% relative to the linear decoder<!--calc-->, and it holds on phoneme-averaged spectrograms (0.67 against 0.56, Sec. 3.2). Mesgarani and Chang reported 0.60 for 24 stereotyped sentences from 83 to 102 electrodes per subject, with filters trained on other speakers and output filtering [[2]](#ref-2), against 13 electrodes here. Pasley et al.'s 0.28 for single trials across 15 participants [[5]](#ref-5) uses another split and averaging and does not rank either.

The closest network work is [concurrent]: a 2015 thesis trained a one-hidden-layer network on ECoG during overt speaking and found it improved pitch but not the speech-power envelope [[7]](#ref-7); a same-season MEG decoder of environmental sounds stayed linear [[8]](#ref-8). Verdict: ahead by design and as a first demonstration. The paper gives no per-patient result, so repetition comes only from later work in five patients [[4]](#ref-4).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening to about 10 min of speech per speaker | Passive listening in clinical sessions | – | standard |
| M02 Training-only supervision | Heard spectrogram as target | Paired stimulus target | – | standard |
| M03 Training and adaptation | Cross-validated fit; network pre-trained as stacked RBMs, early stopping | Per-dataset fit with held-out data | – | standard |
| M04 Use-time action | Passive listening to words and sentences | Listening to presented speech | – | standard |
| M05 Sensors | Subdural ECoG, 2 patients, 13 electrodes, high gamma | Clinical ECoG, high gamma | – | standard |
| M06 Processing and decoding | Three-layer sigmoid network (64 units per layer) to the spectrogram, against a linear decoder on the same input | Linear decoder to spectrogram or envelope (3 of 3 earlier, searched population) (3) | [[3]](#ref-3) (2024): 71.6% words recognized by listeners, ECoG, 9 participants, TIMIT (different metric) | ahead |
| M07 Lexicon and LM | None | No language model | – | standard |
| M08 Output | Spectrogram; no audio | Spectrogram | – | standard |
| M09 Confirmation | None (offline) | Offline study | – | not applicable |
| M10 Correction | None (offline) | Offline study | – | not applicable |
| M11 Reference construction | Presented stimulus; forced-aligned phones | Presented stimulus | – | standard |
| M12 Evaluation | Spectrogram correlation per sentence; phone and modulation correlations | Correlation | – | standard |
| M13 Device and cost | Offline clinical recording | Offline clinical recording | – | standard |

## Where the claims outrun the evidence

- Depth. The Conclusion says networks "with more hidden layers achieved improved performance", but Sec. 3.3 reports no gain beyond three layers, which the authors themselves attribute to overfitting on limited data. The regularization account rests on modulation correlations of 0.404, 0.499 and 0.613 for one to three layers (Fig. 5), with no repeated runs reported per depth.
- Frequency averages. The linear value is printed as 0.012 ± 0.81 against 0.89 ± 0.17 for the network (Sec. 3.1). A mean near zero with a spread of 0.81 is implausible beside a time-average value of 0.67; it is probably a typesetting error and cannot carry the claimed advantage<!--calc-->.
- Statistical unit. Significance is computed over 272 sentences with no per-patient result, and the paper does not say whether the two patients were pooled (Sec. 2.1; Sec. 3.1; Fig. 2A); sentences from one session are not independent, so the p-values overstate the evidence.
- Prosthetic relevance. Recordings come from passive listening and the output is a spectrogram with no intelligibility test (Abstract; Sec. 4), so the stated prosthetic value is untested here.

## What the field needs next

- M06: network and linear decoders fitted per patient on identical folds, with several initializations and per-patient spread.
- M12: an intelligibility measure next to correlation, as later heard-speech work adopted [[3]](#ref-3).
- M03: a training-duration sweep to test the authors' overfitting account of the depth plateau.

## Questions for the authors

- How many cross-validation folds were used, were sentences held out whole, and did both talkers appear in training and test?
- Was one decoder fitted across the 13 electrodes of both patients, or one per patient?
- Was the speech-versus-silence channel selection (t above 30, Sec. 2.2) computed within training folds?
- What is the correct linear frequency-average value in place of 0.012 ± 0.81?
- Were responses to repeated presentations averaged before decoding?

## Appendix: literature search

- Topic: M06 heard-speech reconstruction target representation (appended topic table; this review classifies the decoder family).
- Inclusion rule: human studies that decode an acoustic representation (spectrogram, envelope, modulation energy or sound spectrogram) from intracranial, MEG or EEG recordings made while the person hears speech or natural sound, classified by decoder family, linear or nonlinear network. Production, mimed or imagined speech, classification-only decoders, encoding-only analyses, behavioural studies, reviews, toolboxes and non-human recordings are excluded; versions are merged by title; works the target cites are decided. The population is the searched collection plus the target's reference list, not a census of all attention-decoding studies of the period.
- Counts: topic table 7,345 slot-filled unique studies, 64 pattern-match unique studies. For this review, 56 keyword-match keys from 2016 or earlier (or undated) plus the target's reference list were screened: 3 prior studies, 1 [concurrent], 2 later to 2016.
- Usual design at the target's time: linear decoder in 3 of 3 prior studies (pattern match, classified per study); nonlinear network in 0 of 3; the [concurrent] study is also linear.
- Recall check: network-decoder terms near acoustic terms in collection papers to 2015 gave 4 keys, all inspected; the only neural decoder among them is the [concurrent] production thesis [[7]](#ref-7). Known-item recall 3 of 3.
- Read in full for this review: [[2]](#ref-2), [[5]](#ref-5) (prior); [[3]](#ref-3) (state of the art); [[4]](#ref-4), [[7]](#ref-7), [[8]](#ref-8) at the matching passages. Earlier reads in the topic table: [[9]](#ref-9) (attempted production, Kalman-filter formant decoding, linear) and [[10]](#ref-10) (heard syllables, linear classifier, no reconstruction), both prior; [[11]](#ref-11) and [[12]](#ref-12), both later network decoders.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yang, M., Sheth, S. A., Schevon, C. A., McKhann, G. M., Mesgarani, N. “Speech Reconstruction from Human Auditory Cortex with Deep Neural Networks.” *Proc. Interspeech 2015*, 2015, 1121–1125. doi:[10.21437/Interspeech.2015-294](https://doi.org/10.21437/Interspeech.2015-294). Target. Published ISCA archive version. [wiki: isca-yang15c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yang15c_interspeech/article.md)
2. <a id="ref-2"></a>Mesgarani, N., Chang, E. F. “Selective cortical representation of attended speaker in multi-talker speech perception.” *Nature*, 2012, 485(7397), 233–236. doi:[10.1038/nature11020](https://doi.org/10.1038/nature11020). Prior; deciding prior for M06 (linear spectrogram reconstruction from ECoG, heard speech). [wiki: doi-10.1038-nature11020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-nature11020/article.md)
3. <a id="ref-3"></a>Li, J., Guo, C., Chang, E. F., Li, Y. “Natural speech re-synthesis from direct cortical recordings using a pre-trained encoder-decoder framework.” *bioRxiv*, 2024. doi:[10.1101/2024.12.16.628596](https://doi.org/10.1101/2024.12.16.628596). Later; heard-speech state of the art for M06. [later] [wiki: doi-10.1101-2024.12.16.628596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.12.16.628596/article.md)
4. <a id="ref-4"></a>Akbari, H., Khalighinejad, B., Herrero, J. L., Mehta, A. D., Mesgarani, N. “Towards reconstructing intelligible speech from the human auditory cortex.” *Scientific Reports*, 2019, 9, 874. doi:[10.1038/s41598-018-37359-z](https://doi.org/10.1038/s41598-018-37359-z). Later; same laboratory, network versus linear decoders scored by listeners. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-reconstructing-intelligible-speech-from-the-human-auditory-cortex) [wiki: doi-10.1038-s41598-018-37359-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-018-37359-z/article.md) [wiki: pmc-6351601-audrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6351601-audrecon/article.md) [wiki: pmc-6351601-intelligible](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6351601-intelligible/article.md)
5. <a id="ref-5"></a>Pasley, B. N., David, S. V., Mesgarani, N., Flinker, A., Shamma, S. A., Crone, N. E., et al. “Reconstructing Speech from Human Auditory Cortex.” *PLoS Biology*, 2012, 10(1), e1001251. doi:[10.1371/journal.pbio.1001251](https://doi.org/10.1371/journal.pbio.1001251). Prior; deciding prior for M06 (regularized linear regression, heard speech). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-speech-from-human-auditory-cortex) [wiki: doi-10.1371-journal.pbio.1001251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pbio.1001251/article.md) [wiki: pmc-3269422-pasley](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3269422-pasley/article.md) [wiki: pmc-3269422-speechrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3269422-speechrecon/article.md)
6. <a id="ref-6"></a>O'Sullivan, J. A., Power, A. J., Mesgarani, N., Rajaram, S., Foxe, J. J., Shinn-Cunningham, B. G., et al. “Attentional Selection in a Cocktail Party Environment Can Be Decoded from Single-Trial EEG.” *Cerebral Cortex*, 2015, 25(7), 1697–1706. doi:[10.1093/cercor/bht355](https://doi.org/10.1093/cercor/bht355). Prior; cited by the target (ref. 5); linear envelope reconstruction from EEG.
7. <a id="ref-7"></a>Chakrabarti, S. “Characterization and Decoding of Speech Representations From the Electrocorticogram.” *Old Dominion University*, 2015. doi:[10.25777/he41-jj63](https://doi.org/10.25777/he41-jj63). Concurrent; network decoder of speech power and pitch from ECoG during overt speaking. [concurrent] [wiki: doi-10.25777-he41-jj63](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.25777-he41-jj63/article.md)
8. <a id="ref-8"></a>Faisal, A., Nora, A., Seol, J., Renvall, H., Salmelin, R. “Kernel convolution model for decoding sounds from time-varying neural responses.” *International Workshop on Pattern Recognition in NeuroImaging (PRNI) 2015*, 2015. doi:[10.1109/PRNI.2015.10](https://doi.org/10.1109/PRNI.2015.10). arXiv:[1507.05869](https://arxiv.org/abs/1507.05869). Concurrent; linear MEG decoder of environmental-sound spectrograms. [concurrent] [wiki: arxiv-1507.05869](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1507.05869/article.md)
9. <a id="ref-9"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). Prior; Kalman-filter (linear) decoding of formant frequencies during attempted production. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md)
10. <a id="ref-10"></a>Chang, E. F., Rieger, J. W., Johnson, K., Berger, M. S., Barbaro, N. M., Knight, R. T. “Categorical Speech Representation in Human Superior Temporal Gyrus.” *Nature Neuroscience*, 2010, 13(11), 1428-1432. doi:[10.1038/nn.2641](https://doi.org/10.1038/nn.2641). Prior; heard syllables classified with a linear classifier, no acoustic reconstruction. [wiki: pmc-2967728-categoricalstg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2967728-categoricalstg/article.md)
11. <a id="ref-11"></a>Berezutskaya, J., Ambrogioni, L., Ramsey, N. F., van Gerven, M. A. J. “Towards naturalistic speech decoding from intracranial brain data.” *2022 44th Annual International Conference of the IEEE Engineering in Medicine & Biology Society (EMBC)*, 2022, 3100-3104. doi:[10.1109/EMBC48229.2022.9871301](https://doi.org/10.1109/EMBC48229.2022.9871301). Later; heard-speech network decoder to a compressed GAN latent. [later] [wiki: doi-10.1109-embc48229.2022.9871301](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-embc48229.2022.9871301/article.md)
12. <a id="ref-12"></a>Park, J., Tsukamoto, M., Tanaka, M., Kamitani, Y. “Natural sounds can be reconstructed from human neuroimaging data using deep neural network representation.” *PLoS Biology*, 2025, 23(7), e3003293. doi:[10.1371/journal.pbio.3003293](https://doi.org/10.1371/journal.pbio.3003293). Later; fMRI natural-sound reconstruction through network features; preprint 'Sound reconstruction from human brain activity via a generative model with brain-like auditory features', arXiv:2306.11629 (2023). [later] [wiki: pmc-12313072-natsound](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12313072-natsound/article.md) [wiki: pmc-12313072-natsoundrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12313072-natsoundrecon/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/heard-speech-reconstruction-target-representation.csv`](../../components/M06/heard-speech-reconstruction-target-representation.csv): M06 topic "heard-speech-reconstruction-target-representation", every candidate paper with its decision (7345 slot-filled, 64 pattern match, usual design in 24, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Brain-to-text: decoding spoken phrases from phone representations in the brain](../brain-to-text-decoding-spoken-phrases-from-phone-representations-in-the-brain/) (2015). Phone-model decoder is the EMG recognizer moved to ECoG: standard. 25% WER uses per-phrase dictionaries holding the spoken words; the time-shift null is sound.
- [EEG decoding of spoken words in bilingual listeners: from words to language invariant semantic-conceptual representations](../eeg-decoding-of-spoken-words-in-bilingual-listeners/) (2015). First EEG decoding of heard words across languages: 0.511 vs chance 0.5 in one window, a design taken from fMRI; a later EEG study with read words found no transfer.
- [A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech](../a-communication-paradigm-using-subvocalized-speech-translating-brain-signals-into-speech/) (2016). Subvocal action and SVM decoder are standard; evaluation is behind: no chance level or per-subject result, and 80–92% is one-vs-rest accuracy (implied 5-class 0.44).
- [Articulatory-to-Acoustic Conversion with Cascaded Prediction of Spectral and Excitation Features Using Neural Networks](../articulatory-to-acoustic-conversion-with-cascaded-prediction-of-spectral-and-excitation-features-usi/) (2016). No matched earlier result; a later bidirectional model with 12 times more data halved its F0 error. First learned recurrent EMA-to-speech mapping; equal naturalness of predicted pitch unproven.
- [Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents](../decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents/) (2016). Decoding standard: fMRI-prior EEG source currents, new against 11 prior speech decoders, beat raw sensors in 10 people, with no filtered baseline; own fMRI alone adds nothing over others'.
- [Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS](../fully-implanted-brain-computer-interface-in-a-locked-in-patient-with-als/) (2016). Skin-closed ECoG implant used at home without investigators: standard, one user, skin-closed telemetry predates it; main-text 89% spelling accuracy pools inactive steps, no chance level.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

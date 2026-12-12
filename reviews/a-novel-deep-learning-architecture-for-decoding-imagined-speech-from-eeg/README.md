# A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG

Jerrin Thomas Panachakel, A. G. Ramakrishnan, T. V. Ananthapadmanabha. IEEE AIBEC 2019, Vienna (first public October 2019); preprint 2020. [arXiv:2003.09374](https://arxiv.org/abs/2003.09374)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | ASU protocol: visual cue, paced beeps, prompt imagined three times; no user training | Cued imagery trials |  | ● Standard (Dataset protocol.) |
| M02 Teacher signal | Class labels, sigmoid output | Class labels |  | ● Standard (No training-only signal.) |
| M03 Train / calibrate | Per-participant training from scratch; optimiser, epochs and stopping unstated | Per-participant supervised training |  | ✕ Not reported (Training settings absent (Sec. IV).) |
| M04 Use-time act | Cued imagined 'in' vs 'cooperate', offline | Cued imagined speech |  | ● Standard (Word cue precedes imagery.) |
| M05 Sensing | 64-channel EEG, 256 Hz, 8-70 Hz; 9 + 9 channels ranked by CSP weights | Full montage or fixed channel set |  | ● Standard (Channel count tuned on S9 folds (Fig. 1).) |
| M06 Decoding | Each CSP channel pair a 24-feature DWT sample; 4x40 dense network; majority vote over 9 outputs | One feature vector or matrix per trial from all channels | 35 of 35 | ▲ Ahead (No earlier decoder votes over channels; epoch voting precedes it; no ablation.) |
| M07 Runtime aids | None (two words) | No lexicon |  | – Not applicable (Closed binary set.) |
| M08 Output | One of two word labels per trial | Class label |  | ● Standard (Binary output.) |
| M09 Confirmation | Offline | None |  | – Not applicable (No feedback.) |
| M10 Correction | Offline | None |  | – Not applicable (No correction.) |
| M11 Eval reference | Cued prompt identity | Cue identity as label |  | ● Standard (S10, S14 dropped (80 trials).) |
| M12 Evaluation | Per-participant 10-fold CV, trial-grouped; 4 participants; no chance level or test | Cross-validation within participant |  | ● Standard (Comparators copied, not rerun on the target's folds.) |
| M13 Hardware & limits | Offline analysis | Offline |  | – Not applicable (No device or timing.) |

</details>

## Verdict

At publication the headline, 71.8% for imagined "in" versus "cooperate" over four participants of the ASU dataset [[1]](#ref-1), sat 5.8 points below the 77.6% the authors give for the best prior method on the same participants, Nguyen et al.'s tangent-space RVM [[2]](#ref-2) (Sec. V)<!--calc-->; today the same group reports above 90% for every participant on whole held-out trials [[3]](#ref-3) [later], and a trial-grouped re-implementation of tangent-space decoding reaches a median of about 0.75 [[4]](#ref-4) [later]. The decoder (M06), the one changed component, is ahead by design: none of the 35 earlier imagined-speech EEG decoders identified splits a trial's channels into separate samples and votes over them (Appendix), though Nguyen et al. vote over time epochs (Sec. 5.3) [[2]](#ref-2) and no run isolates what the channel split adds. The Abstract's claim that DNNs had not been used for imagined speech fails against Saha and Fels [[5]](#ref-5) and against the target's own reference 9 [[6]](#ref-6). On this pair the words differ in pace (T of 1 s and 1.4 s, Sec. III-A) and cue, which separate the classes "without reflecting inner speech" [[4]](#ref-4).

## Against the field, component by component

### M06 Decoder: channels as samples, a deep network and a trial vote

**Usual approach:** One feature vector or matrix per trial from all channels: none of 35 earlier imagined-speech EEG decoders splits channels into separate samples, and 24 of them use hand-crafted features with a shallow classifier (Appendix). The closest prior uses the same wavelet features: Sereshkeh et al. concatenate them from 62 electrodes into one 496-dimensional vector for a perceptron with one hidden layer of 10 units [[7]](#ref-7) (thesis chapter [[8]](#ref-8)). The target makes each CSP-ranked channel pair a 24-dimensional sample for four hidden layers of 40 units and votes over 9 outputs per trial (Secs. III-C, IV).

**State of the art:** On the same task, the group's [later] ResNet50 decoder reports above 90% for all six participants, maximum 95.5%, augmenting training data only and testing whole trials [[3]](#ref-3): at least 18 points above the target's 71.8%<!--calc-->. Tates et al. (2026) [later], with all segments of a trial in one fold, obtain a median of about 0.75 [[4]](#ref-4), close to the target.

Suppes et al. fit a classifier to each sensor, but on averaged trials, and "report here only on the best EEG sensor" (Results) [[9]](#ref-9); there is no vote. Saha and Fels pool channels in a cross-covariance input to a deep network [[5]](#ref-5). Nguyen et al. fuse all selected channels in one covariance descriptor, but their baselines multiply samples along time, three overlapping epochs per trial, and assign the trial label "by voting mechanism" over nine predicted labels (Sec. 5.3) [[2]](#ref-2). The group's INDICON paper applies the same split on another dataset [[10]](#ref-10) [concurrent]. Verdict: ahead by design, repeated over four participants.

What the design buys is not shown: no run feeds the same 24 features concatenated, to a shallow classifier, or without the vote (Secs. IV-V). The authors justify the split by "the high correlation between the signals in various channels" (Sec. III-B), which also makes the nine votes far from independent<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | ASU protocol: visual cue, paced beeps, prompt imagined three times; no user training | Cued imagery trials | – | standard |
| M02 Training-only supervision | Class labels, sigmoid output | Class labels | – | standard |
| M03 Training and adaptation | Per-participant training from scratch; optimiser, epochs and stopping unstated | Per-participant supervised training | – | not reported |
| M04 Use-time action | Cued imagined 'in' vs 'cooperate', offline | Cued imagined speech | – | standard |
| M05 Sensors | 64-channel EEG, 256 Hz, 8-70 Hz; 9 + 9 channels ranked by CSP weights | Full montage or fixed channel set | – | standard |
| M06 Processing and decoding | Each CSP channel pair a 24-feature DWT sample; 4x40 dense network; majority vote over 9 outputs | One feature vector or matrix per trial from all channels (35) | Same task: above 90%, all six participants [[3]](#ref-3) [later]; trial-grouped folds: median 0.75 [[4]](#ref-4) [later] | ahead |
| M07 Lexicon and LM | None (two words) | No lexicon | – | not applicable |
| M08 Output | One of two word labels per trial | Class label | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Cued prompt identity | Cue identity as label | – | standard |
| M12 Evaluation | Per-participant 10-fold CV, trial-grouped; 4 participants; no chance level or test | Cross-validation within participant | – | standard |
| M13 Device and cost | Offline analysis | Offline | – | not applicable |

## Where the claims outrun the evidence

- The Abstract says "DNN has not been employed as a classifier in decoding imagined speech". Zhao and Rudzicz, the target's reference 9, report a deep-belief network on features that include imagined-speech EEG [[6]](#ref-6); Saha and Fels published a CNN, RNN and deep-autoencoder decoder at AAAI-19 [[5]](#ref-5); 3 of 35 earlier decoders use deep networks (Appendix).
- The channel count was chosen from "the 10-fold cross-validation accuracy" of subject S9 (Fig. 1); nothing indicates separate selection data, so S9's 86.2% (Table I), the participant closest to the best prior (88.0%), is likely tuned on the same folds<!--calc-->.
- Sec. V says the method beats every method "except" Tangent + RVM Method 2, yet Method 1 is higher for S5 (65.8 against 64.5) and S8 (76.9 against 71.0) in Table I<!--calc-->. The authors concede the method is "lower than the best reported in the literature" (Sec. V, p. 4).
- The stated best, 77.6 ± 5.7%, is not the mean of its Method 2 row, 77.9% (Table I)<!--calc-->; Nguyen et al. report 80.1% over six participants for this task (Table 2) [[2]](#ref-2); the target drops S10 and S14 for having 80 trials (Sec. III-A).
- The comparators are copied, not rerun: Nguyen et al. split whole trials, 160 for training and 40 for testing (Sec. 5.2) [[2]](#ref-2), so the protocols are not shown to match.

## What the field needs next

- M06: the same 24 features per channel pair with the channels concatenated, with a linear classifier, and with the vote replaced by averaged probabilities, on identical trial-grouped folds.
- M05: a channel count fixed on separate selection data or by nested cross-validation, for all six participants.
- M12: the comparators rerun on the target's grouped folds, with a chance bound and the post-imagery control Tates et al. use [[4]](#ref-4).

## Questions for the authors

- How many training epochs, which optimiser and which stopping rule did the DNN use, and was any of it chosen on the test folds?
- Were the CSP filters fitted on training trials only within each fold?
- What accuracy do S10 and S14 reach with their 80 trials?

## Appendix: literature search

**M06 imagined-speech-eeg-channel-as-sample-vote.** Inclusion rule: scalp-EEG decoders of imagined, covert or inner speech into a closed set of words, syllables, vowels or commands that report accuracy, first public before 2019-04 (target first public 2019-10 at AIBEC; [concurrent] 2019-04 to 2020-04). Design compared: channels classified as separate samples and fused by a vote per trial, against one feature vector or matrix per trial; decoder family recorded. Per-sensor classifiers reported only for the best sensor count as per-channel, not as a vote. Reviews, overt-only, perception-only, MEG, intracranial, attempted speech of impaired participants and synthetic-data studies excluded; versions once; papers of one group counted separately.

Counts: slot-filled 7,345 unique studies; topic keyword matches 167 unique studies, plus 11 found only by the main-text keyword search for channel voting; title search over the collection for imagined, covert, inner, unspoken or silent speech, speech imagery and imagined words, syllables, vowels or phonemes, first public up to 2019-04; every candidate decided (included or excluded as [concurrent], [later], date unresolved, reviews, analyses without a decoder, overt, perception-only, motor imagery, attempted speech of a locked-in participant or intracranial). Target-time population: 35 prior unique studies. 12 in the collection (Suppes 1997, Deng 2010, Torres-Garcia 2012, Mohanchandra 2016, Min 2016, Yoshimura 2016, Nasrabadi 2017, Nguyen 2017, Sereshkeh 2017-2018, Jahangiri 2018, Nguyen 2019, Saha and Fels 2019); 23 outside it, labelled from published descriptions: DaSalla 2009, Porbadnigk 2009, D'Zmura 2009, Brigham and Kumar 2010, Chi 2011, Wang 2013, Matsumoto and Hori 2014, Riaz 2014, Salama 2014, Zhao and Rudzicz 2015 (abstract), Torres-Garcia 2016, Idrees and Farooq 2016, Rojas and Ramos 2016, Sun and Qin 2016, Pawar and Dhage 2017, Sree and Kavitha 2017, Gonzalez-Castaneda 2017, Balaji 2017 (abstract), Kumar 2018, Qureshi 2018, Cooney 2018 (abstract), Biswas and Sinha 2018, Garcia-Salinas 2019. Usual design: one feature vector or matrix per trial, 35 of 35 by these labels; channels as separate samples with a vote, 0 of 35; hand-crafted features with a shallow classifier 24, deep network 3 (Zhao and Rudzicz 2015, Sree and Kavitha 2017, Saha and Fels 2019), other 2, unclassified 6. Labels for 8 studies with source text come from their methods passages and keyword matches; 27 from published descriptions, abstracts and the target's Sec. II. Per-sensor classification reported for the best sensor only: 1 (Suppes 1997). Vote over time epochs of one trial: Nguyen 2017 baselines (Sec. 5.3). Main-text keyword search of 2,974 collection texts first public up to 2019: 36 mention voting, none fuses channels by vote in a speech decoder; the 11 extra keyword matches of the whole collection include no prior speech decoder with that design. Date unresolved: 3 (2019, month not established). [concurrent]: the group's INDICON 2019 paper [[10]](#ref-10) with the same design, and four others. [later] with a per-channel plurality vote: Sharon and Murthy (2020) and Sharon (2025). Papers read at the deciding passage: [[8]](#ref-8), [[9]](#ref-9), [[5]](#ref-5), [[2]](#ref-2) (priors); [[3]](#ref-3), [[4]](#ref-4) (state of the art). Known-item recall: 0.4 for the topic keywords over study records (2 of 5 seeds), 3 of 5 with the title search; Nguyen 2017 (no title in its record) and Suppes 1997 (no speech term in its title) entered through the target's citations and the earlier topic table.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG.” *IEEE Austria International Biomedical Engineering Conference (AIBEC 2019), Vienna; arXiv preprint*, 2019. arXiv:[2003.09374](https://arxiv.org/abs/2003.09374). Target; presented at AIBEC 2019 (20-21 October 2019); arXiv v1 2020-03-19 is the preprint of that paper. [wiki: arxiv-2003.09374](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.09374/article.md)
2. <a id="ref-2"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; the ASU dataset and the target's main comparator (ref. [2]). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
3. <a id="ref-3"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9, 135371–135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Later; same group; in versus cooperate on the ASU dataset. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-using-transfer-learning) [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
4. <a id="ref-4"></a>Tates, A., Matran-Fernandez, A., Halder, S., Daly, I. “Unpacking the Success of Riemannian Tangent Space Decoding for Speech Imagery.” *IEEE MetroXRAINE 2026 (in press)*, 2026. <https://repository.essex.ac.uk/43678/> Later; trial-grouped re-evaluation of the ASU data. [later] [wiki: essex-43678-riemann](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/essex-43678-riemann/article.md)
5. <a id="ref-5"></a>Saha, P., Fels, S. “Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG.” *Proceedings of the AAAI Conference on Artificial Intelligence (AAAI-19)*, 2019, 33, 10019–10020. doi:[10.1609/aaai.v33i01.330110019](https://doi.org/10.1609/aaai.v33i01.330110019). arXiv:[1904.04352](https://arxiv.org/abs/1904.04352). Prior; deep network on channel cross-covariance; presented at AAAI-19 (January 2019). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg) [wiki: arxiv-1904.04352](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04352/article.md)
6. <a id="ref-6"></a>Zhao, S., Rudzicz, F. “Classifying phonological categories in imagined and articulated speech.” *2015 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2015, 992–996. doi:[10.1109/ICASSP.2015.7178118](https://doi.org/10.1109/ICASSP.2015.7178118). Prior; the target's ref. [9]; KaraOne dataset; deep-belief network on multimodal features including imagined-speech EEG (abstract).
7. <a id="ref-7"></a>Sereshkeh, A. R., Trott, R., Bricout, A., Chau, T. “EEG Classification of Covert Speech Using Regularized Neural Networks.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(12), 2292–2300. doi:[10.1109/TASLP.2017.2758164](https://doi.org/10.1109/TASLP.2017.2758164). Prior; the target's ref. [7]; its methods are reproduced in the first author's 2018 thesis.
8. <a id="ref-8"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior; thesis containing the 2017 regularized-neural-network study cited by the target as ref. [7]. [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
9. <a id="ref-9"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965–14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; per-sensor classification of averaged trials. [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
10. <a id="ref-10"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “Decoding Imagined Speech using Wavelet Features and Deep Neural Networks.” *2019 IEEE 16th India Council International Conference (INDICON)*, 2019, 1–4. doi:[10.1109/INDICON47234.2019.9028925](https://doi.org/10.1109/INDICON47234.2019.9028925). arXiv:[2003.10433](https://arxiv.org/abs/2003.10433). Concurrent; same group; channel-as-sample DNN on the KaraOne dataset. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks) [wiki: arxiv-2003.10433](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.10433/article.md)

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
- [`components/M06/imagined-speech-eeg-channel-as-sample-vote.csv`](../../components/M06/imagined-speech-eeg-channel-as-sample-vote.csv): M06 topic "imagined-speech-eeg-channel-as-sample-vote", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 22, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Continuous Silent Speech Recognition System for AlterEgo, a Silent Speech Interface](../a-continuous-silent-speech-recognition-system-for-alterego-a-silent-speech-interface/) (2019). No shared measure: 14.8-16.4% error on unseen sentences (20-word vocabulary) from silent EMG; CTC beats the thesis's own classifier, but 10.7% likely relies on test sentences in its language model.
- [A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method](../a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method/) (2019). Needs-oriented prompt text is behind: designed, phoneme-balanced patient corpora with recognition results predate it. The claimed SSR gain has no test set or numbers.
- [Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity](../classification-of-articulator-movements-and-movement-direction-from-se/) (2019). HD-ECoG articulator and tongue-direction classes and patch sweep are standard; the ca. 1 cm² area picks and scores positions on the same trials (evaluation behind).
- [Decoding Imagined Speech using Wavelet Features and Deep Neural Networks](../decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks/) (2019). Channel-as-sample DNN with a vote is standard: no ablation, shared with the group's [concurrent] ref. [10]. Evaluation is behind: no chance, spread or separate selection data.
- [Decoding speech from spike-based neural population recordings in secondary auditory cortex of non-human primates](../decoding-speech-from-spike-based-neural-population-recordings-in-secondary-auditory-cortex-of-no/) (2019). First speech audio reconstructed from monkey auditory-cortex spikes (a ferret study came earlier), but the five test words are replayed training tokens, so its edge over human ECoG is unshown.
- [Deep learning as a tool for neural data analysis: Speech classification and cross-frequency coupling in human sensorimotor cortex](../deep-learning-as-a-tool-for-neural-data-analysis-speech-classification-and-cross-frequency-coupl/) (2019). First ECoG classifier of a 54-57-syllable set (38.3% in the preprint, 55.1% published); its "deep" networks have one hidden layer, and revisions lifted the baseline more than the network.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

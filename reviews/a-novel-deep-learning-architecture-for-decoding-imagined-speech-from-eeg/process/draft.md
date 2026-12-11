# A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG

Jerrin Thomas Panachakel, A. G. Ramakrishnan, T. V. Ananthapadmanabha. IEEE AIBEC 2019, Vienna (first public October 2019); preprint 2020. [arXiv:2003.09374](https://arxiv.org/abs/2003.09374)

## Verdict

At publication the headline, 71.8% for imagined "in" versus "cooperate" over four participants of the ASU dataset [[1]](#ref-1), sat below the 77.6% the authors give for the best prior method on the same participants, Nguyen et al.'s tangent-space RVM [[2]](#ref-2) (Sec. V); today the same group reports above 90% for every participant on this task [[3]](#ref-3) [later], while a trial-grouped re-analysis puts the task at a median of 0.75 [[4]](#ref-4) [later]. The decoder (M06), the one changed component, is ahead by design: no earlier imagined-speech EEG decoder splits a trial's channels into separate samples and votes over them (Appendix), though no run isolates what the split adds. The 5.8-point deficit is not like for like: Nguyen et al. partition overlapping epochs of the same trials at random [[2]](#ref-2), which inflates accuracy on this dataset by about 15 points [[4]](#ref-4)<!--calc-->. The Abstract's claim that DNNs had not been used for imagined speech does not hold against Saha and Fels [[5]](#ref-5).

## Against the field, component by component

### M06 Decoder: channels as samples, a deep network and a trial vote

**Usual approach:** One feature vector or matrix per trial from all channels, then a shallow classifier: 16 of 22 earlier imagined-speech EEG decoders use hand-crafted features with a shallow classifier and none splits channels into separate samples (Appendix). The closest prior uses the same wavelet features: Sereshkeh concatenates them from 62 electrodes into one 496-dimensional vector for a perceptron with one hidden layer of 10 units [[6]](#ref-6). The target makes each CSP-ranked channel pair a 24-dimensional sample for four hidden layers of 40 units and votes over 9 outputs per trial (Secs. III-C, IV).

**State of the art:** On the same task and data, the group's [later] ResNet50 decoder with window augmentation reports above 90% for all six participants, maximum 95.5% [[3]](#ref-3); with all segments of a trial kept in one fold, Tates et al. (2026) [later] obtain a median of 0.75 on in versus cooperate [[4]](#ref-4). The target's 71.8% is close to the second figure and about 18 points below the first<!--calc-->.

Suppes et al. fit a classifier to each sensor, but on averaged trials, and "report here only on the best EEG sensor" (Results) [[7]](#ref-7); there is no vote. Saha and Fels use a deep network on channel cross-covariance, which pools channels rather than separating them [[5]](#ref-5). Nguyen et al. classify covariance descriptors of all selected channels jointly [[2]](#ref-2). The group's own INDICON paper applies the same split on another dataset [[8]](#ref-8) [concurrent]. Verdict: ahead by design, repeated over four participants.

What the design buys is not shown: no run feeds the same 24 features concatenated, to a shallow classifier, or without the vote (Secs. IV-V), so the result is not attributable to the split rather than the CSP ranking or the network. The authors justify the split by "the high correlation between the signals in various channels" (Sec. III-B); correlated samples add less information than their count suggests, and nine correlated votes are not nine independent decisions<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | ASU protocol: visual cue, paced beeps, prompt imagined three times; no user training | Cued imagery trials | – | standard |
| M02 Training-only supervision | Class labels, sigmoid output | Class labels | – | standard |
| M03 Training and adaptation | Per-participant training from scratch; optimiser, epochs and stopping unstated | Per-participant supervised training | – | not reported |
| M04 Use-time action | Cued imagined 'in' vs 'cooperate', offline | Cued imagined speech | – | standard |
| M05 Sensors | 64-channel EEG, 256 Hz, 8-70 Hz; 9 + 9 channels ranked by CSP weights | Full montage or fixed channel set | – | standard |
| M06 Processing and decoding | Each CSP channel pair a 24-feature DWT sample; 4x40 dense network; majority vote over 9 outputs | One feature vector or matrix per trial from all channels (22) | Same task: above 90%, all six participants [[3]](#ref-3) [later]; trial-grouped folds: median 0.75 [[4]](#ref-4) [later] | ahead |
| M07 Lexicon and LM | None (two words) | No lexicon | – | not applicable |
| M08 Output | One of two word labels per trial | Class label | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Cued prompt identity | Cue identity as label | – | standard |
| M12 Evaluation | Per-participant 10-fold CV, trial-grouped; 4 participants; no chance level or test | Cross-validation within participant | – | standard |
| M13 Device and cost | Offline analysis | Offline | – | not applicable |

## Where the claims outrun the evidence

- The Abstract says "DNN has not been employed as a classifier in decoding imagined speech". Saha and Fels had published a CNN, RNN and deep-autoencoder decoder for imagined speech EEG at AAAI-19 [[5]](#ref-5), and 2 of 22 earlier decoders use deep networks (Appendix). The target's own reference 7 is a neural-network classifier on the same DWT features [[6]](#ref-6).
- The channel count was chosen from "the 10-fold cross-validation accuracy" of subject S9 (Fig. 1), whose folds also give S9's 86.2% (Table I), the participant closest to the best prior (88.0%).
- The Abstract calls the accuracies "comparable to the state-of-the-art results"; the authors concede the method is "lower than the best reported in the literature" (Sec. V, p. 4), and Table I shows a 10.9-point gap for S8 against the "around 2 to 10%" in the text<!--calc-->.
- The stated best, 77.6 ± 5.7%, does not match the mean of the Method 2 row it summarizes, 77.9% (Table I)<!--calc-->. Nguyen et al. report 80.1% over six participants for this task (Table 3) [[2]](#ref-2); the target drops S10 and S14 for having 80 trials (Sec. III-A).
- The comparison runs one way: the target keeps all channels of a trial in one fold (Sec. V), while the Nguyen et al. rows of Table I come from folds that split overlapping epochs of the same trials [[2]](#ref-2). Grouping lowers the median on this dataset from 0.89 to 0.74 [[4]](#ref-4), so the 5.8-point deficit overstates the true gap<!--calc-->.

## What the field needs next

- M06: the same 24 features per channel pair with the channels concatenated, with a linear classifier, and with the vote replaced by averaged probabilities, on identical trial-grouped folds.
- M05: a channel count fixed on separate selection data or by nested cross-validation, reported for all six participants of the task.
- M12: the comparators rerun on the target's grouped folds, with a chance bound and the post-imagery control Tates et al. use [[4]](#ref-4).

## Questions for the authors

- How many training epochs, which optimiser and which stopping rule did the DNN use, and was any of it chosen on the test folds?
- Were the CSP filters fitted on training trials only within each fold?
- What accuracy do S10 and S14 reach with their 80 trials?

## Appendix: literature search

**M06 imagined-speech-eeg-channel-as-sample-vote.** Inclusion rule: scalp-EEG decoders of imagined, covert or inner speech into a closed set of words, syllables, vowels or commands that report accuracy, first public before 2019-04 (target first public 2019-10 at AIBEC; [concurrent] 2019-04 to 2020-04). Design compared: channels classified as separate samples and fused by a vote per trial, against one feature vector or matrix per trial; decoder family recorded. Per-sensor classifiers reported only for the best sensor count as per-channel, not as a vote. Reviews, overt-only, perception-only, MEG, intracranial and synthetic-data studies excluded; versions once; papers of one group counted separately.

Counts: slot-filled 7,345 unique studies; topic keyword matches 167 unique studies, plus 11 found only by the main-text keyword search for channel voting; every candidate decided (5 included, the rest excluded as [concurrent], [later], date unresolved, reviews, analyses without a decoder, intracranial or perception-only). Target-time population: 22 prior unique studies, 12 in the collection and 10 known from published descriptions (DaSalla 2009, Brigham and Kumar 2010, Chi 2011, Wang 2013, Torres-Garcia 2016, Idrees and Farooq 2016, Rojas and Ramos 2016, Pawar and Dhage 2017, Sree and Kavitha 2017, Qureshi 2018). Usual design: one feature vector or matrix per trial from all channels, 22 of 22; channels as separate samples with a vote, 0 of 22; hand-crafted features with a shallow classifier 16, deep network 2 (Saha and Fels 2019, Sree and Kavitha 2017), other 2, unclassified 2. Labels for 8 studies with source text come from their methods passages and keyword matches; the other 14 from published descriptions and the target's Sec. II. Per-sensor classification reported for the best sensor only: 1 (Suppes 1997). Main-text keyword search of 2,974 collection texts first public up to 2019: 36 mention voting, none fuses channels by vote in a speech decoder; the 11 extra keyword matches of the whole collection include no prior speech decoder with that design. Date unresolved: 3 (2019, month not established). [concurrent]: the group's INDICON 2019 paper [[8]](#ref-8) with the same design, and four others. [later] with a per-channel plurality vote: Sharon and Murthy (2020) and Sharon (2025). Papers read at the deciding passage: [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5), [[2]](#ref-2) (priors); [[3]](#ref-3), [[4]](#ref-4) (state of the art). Known-item recall of the topic pattern: 0.4 (2 of 5 seeds; Nguyen 2017, Min 2016 and Suppes 1997 were added from the population of the earlier topic table).

## References

Numbered by first citation. BibTeX in the same order and keys: [a-novel-deep-learning-architecture-for-decoding-imagined-speech-from-eeg.bib](a-novel-deep-learning-architecture-for-decoding-imagined-speech-from-eeg.bib).

1. <a id="ref-1"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG.” *IEEE Austria International Biomedical Engineering Conference (AIBEC 2019), Vienna; arXiv preprint*, 2019. arXiv:[2003.09374](https://arxiv.org/abs/2003.09374). Target; presented at AIBEC 2019 (20-21 October 2019); arXiv v1 2020-03-19 is the preprint of that paper. [wiki: arxiv-2003.09374](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.09374/article.md)
2. <a id="ref-2"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; the ASU dataset and the target's main comparator (ref. [2]). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
3. <a id="ref-3"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9, 135371–135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Later; same group; in versus cooperate on the ASU dataset. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-using-transfer-learning) [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
4. <a id="ref-4"></a>Tates, A., Matran-Fernandez, A., Halder, S., Daly, I. “Unpacking the Success of Riemannian Tangent Space Decoding for Speech Imagery.” *IEEE MetroXRAINE 2026 (in press)*, 2026. <https://repository.essex.ac.uk/43678/> Later; trial-grouped re-evaluation of the ASU data. [later] [wiki: essex-43678-riemann](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/essex-43678-riemann/article.md)
5. <a id="ref-5"></a>Saha, P., Fels, S. “Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG.” *Proceedings of the AAAI Conference on Artificial Intelligence (AAAI-19)*, 2019, 33, 10019–10020. doi:[10.1609/aaai.v33i01.330110019](https://doi.org/10.1609/aaai.v33i01.330110019). arXiv:[1904.04352](https://arxiv.org/abs/1904.04352). Prior; deep network on channel cross-covariance; presented at AAAI-19 (January 2019). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg) [wiki: arxiv-1904.04352](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04352/article.md)
6. <a id="ref-6"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior; thesis containing the 2017 regularized-neural-network study cited by the target as ref. [7]. [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
7. <a id="ref-7"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965–14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; per-sensor classification of averaged trials. [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
8. <a id="ref-8"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “Decoding Imagined Speech using Wavelet Features and Deep Neural Networks.” *2019 IEEE 16th India Council International Conference (INDICON)*, 2019, 1–4. doi:[10.1109/INDICON47234.2019.9028925](https://doi.org/10.1109/INDICON47234.2019.9028925). arXiv:[2003.10433](https://arxiv.org/abs/2003.10433). Concurrent; same group; channel-as-sample DNN on the KaraOne dataset. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks) [wiki: arxiv-2003.10433](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.10433/article.md)

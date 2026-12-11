# Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals

Vasileios G. Kanas, Iosif Mporas, Heather L. Benz, Kyriakos N. Sgarbas, Anastasios Bezerianos, Nathan E. Crone. IEEE Transactions on Biomedical Engineering 61(4):1241-1250, 2014. [doi:10.1109/TBME.2014.2298897](https://doi.org/10.1109/TBME.2014.2298897)

## Verdict

When it appeared in January 2014, this paper [[1]](#ref-1) was the first speech activity detector built on ECoG (Appendix), at 98.8% (Abstract); the only earlier neural detector, attempted speech from intracortical firing rates, reported mean minimum detection costs of 0.2533 to 0.2980 [[2]](#ref-2), not comparable with 98.8%, and Stuart et al. 2022 report 94.1% over 5 ECoG participants on held-out sessions with balanced labels [[3]](#ref-3) [later], a stricter protocol. The detector (M06) is ahead as the first ECoG demonstration, but its feature design is not new: electrode-by-frequency-bin screening across 0-550 Hz had already been used for ECoG phoneme-versus-rest control [[4]](#ref-4). The headline outruns its evidence (M12): the score is a speech-window hit rate with no false-alarm rate (§III.D), and the band count, cluster set and smoothing behind 98.84% are each the best cell of the tables that report them (Tables II, IV). The "optimal 8 Hz" conclusion rests on a 0.85-point lead over 4 Hz bands with no spread<!--calc-->.

## Against the field, component by component

### M06 Detector: first ECoG speech activity detector

**Usual approach:** no earlier ECoG study detected speech activity over time; the one prior neural detector, 1 of 1 (Appendix), modelled attempted speech from intracortical firing rates and scored misses and false alarms by equal error rate and detection cost [[2]](#ref-2). The paper moves detection to ECoG and clusters RelieF scores instead of a top-K cut (§II).

**State of the art:** Stuart et al. 2022 [[3]](#ref-3) [later] report 94.1% mean accuracy for overt words, 5 ECoG participants, a held-out session per fold and chance at 50% (§§III.E, IV.C.1, V.A); different scorer and split.

Ahead under first demonstration: no ECoG detector precedes it among 45 included detector studies with source text and 7 without (Appendix); the closest earlier capability used spike rates in a locked-in volunteer [[2]](#ref-2). Repetition is two cue tasks in one patient, 95.35% auditory and 90.34% visual (§IV.B). The features are standard: whole-band electrode-by-frequency screening in 2 Hz bins preceded it [[4]](#ref-4), and the cluster count is "manually selected" (§III.C), so clustering moves the hand-set parameter rather than removing it.

### M12 Evaluation: what the 98.8% measures

**Usual approach:** of 4 earlier speech decoders that selected channels or features from data (Appendix), 2 selected on the scored data and said so [[5]](#ref-5), [[6]](#ref-6), 1 used a separate screening run [[4]](#ref-4).

**State of the art:** Stuart et al. 2022 hold out whole sessions and balance labels [[3]](#ref-3) [later].

This undoes two named conclusions. "98.8% accuracy" (Abstract) is speech-class recall by the §III.D definition; labelling every frame as speech would score 100%<!--calc-->, and no false-alarm rate or class proportion is given (§IV). The 45 band-by-cluster cells (Table II) and 16 smoothing cells (Table IV) were each resolved to their best cross-validated value, which is the value reported<!--calc-->; the data behind the 24-point SVM grid are not stated (§III.D). The 3.59-point smoothing gain (§IV.A) cuts misses from 4.75% to 1.16%, a 76% relative reduction, with T and L chosen by the same scores<!--calc-->. Fold unit and the placement of RelieF ranking are not stated; with half-overlapping frames, frame-level folds would leak test frames into training<!--calc-->. Not reported rather than behind: only 1 of the 4 earlier selectors kept selection off the scored data (Appendix), short of three.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued overt repetition of 12 syllables, visual and auditory cue tasks, 120 trials each | Cued task trials | – | standard |
| M02 Training-only supervision | Patient's audio manually segmented into speech, silence and noise | Audio-derived speech/silence labels | – | standard |
| M03 Training and adaptation | Per-patient SVM with RelieF ranking and k-means clustering of scores | Per-participant training | – | standard |
| M04 Use-time action | Overt syllables, offline | Cued overt speech | – | standard |
| M05 Sensors | Clinical 64-electrode grid, right hemisphere, 55 channels kept, one patient | Clinical ECoG grids | – | standard |
| M06 Processing and decoding | Full-band log PSD in 2^q bands per electrode, RelieF ranking clustered into 5 groups, RBF SVM, two-step smoothing | No earlier ECoG detector; one intracortical spike-rate detector (1) | Overt words, ECoG, 5 participants, held-out sessions, balanced labels: 94.1% [[3]](#ref-3) [later] | ahead |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Speech or non-speech per frame | Speech/non-speech state | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Hand-segmented audio; noisy intervals excluded | Audio-derived labels | – | standard |
| M12 Evaluation | 10-fold cross-validation of unstated unit; speech-window hit rate; settings chosen as best cells of the reported tables | Selection on the scored data, stated (2) | – | not reported |
| M13 Device and cost | Offline; no code or data released | Offline | – | not applicable |

## Where the claims outrun the evidence

- "Optimal ... 8 Hz" (Abstract, §IV.A): 95.25% at 8 Hz against 94.4% at 4 Hz (Table II, column M1) is a 0.85-point lead from one cross-validation of one patient<!--calc-->.
- Frame length is not recoverable (§III.B): 256 samples at 10 kHz is 25.6 ms<!--calc-->, yet each frame gives PSD values every 1 Hz up to 256 Hz, which needs about a second of data.
- The top band is 168-216 Hz (Fig. 5a) and the top electrode lies over posterior STG (Table V) during overt speech; muscle, acoustic or self-hearing sources are untested, unlike the auditory-electrode removal of Stuart et al. 2022 [[3]](#ref-3) [later].
- Labelling of stimulus playback in the auditory task is not stated (§III.A), and noisy intervals were dropped (§III.B).
- The "first time" claim (§V) holds for ECoG, not for neural detection in general [[2]](#ref-2); the authors themselves note that words remain untested.

## What the field needs next

- M12: report hit and false-alarm rates with trial- or session-level folds, all settings nested inside training folds.
- M06: compare clustered RelieF selection with a fixed high-gamma band and a top-K cut at equal feature counts, in several patients with auditory electrodes removed.

## Questions for the authors

- Is "accuracy" the speech-window hit rate of §III.D or the fraction of all frames correct? What are the false-alarm rate and class proportions?
- Were folds formed over frames or trials, and were RelieF ranking and clustering computed inside each training fold?
- At what sampling rate and FFT length were the 1 Hz PSD values computed?

## Appendix: literature search

**M06 ecog-speech-activity-detector-design.** Inclusion rule: detectors that decide speech present versus absent over time from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical; fNIRS checked), any speech mode, taken from the existing topic table (289 candidate records, each with an include or exclude decision) and re-dated to this paper (first public 2014-01; prior before 2013-07, [concurrent] 2013-07 to 2014-07, [later] after). Precedents from any neural signal count; surface EMG and other non-neural sensors are outside the population because they record articulator muscles rather than cortex. Counts: slot-filled 7,345 unique studies; keyword matches 22 unique studies in slot records plus source-text keyword matches. Included: 45 unique studies with source text and 7 without. Prior: 1 (Matthews 2012, intracortical firing rates, attempted speech); [concurrent] 0; [later] 43 with source text (among them Stuart et al. 2022) and 7 without (among them the same group's real-time ECoG detector of August 2014). Earlier ECoG detectors: 0 of 1 prior. Boundary priors from the target's reference list, excluded from the count as trial-level classifiers without event timing: Leuthardt et al. 2011 (ECoG phoneme-versus-rest screening and cursor control) [[4]](#ref-4) and DaSalla et al. 2009 (EEG imagined vowels versus no action). Known-item recall 1.0 (2 of 2 seeds). Read in full: [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3).

**M12 neural-speech-channel-selection-validation.** Inclusion rule: speech decoders from EEG, MEG, ECoG or intracortical recordings that decode from a channel or feature subset smaller than the recorded array or rank channels by decoding, re-dated to this paper; design classified by whether selection is kept off the scored data. Counts: slot-filled 6,960 unique studies; keyword matches 37 unique studies, 410 records matched in the source text only. Prior 4: selection on scored data, stated, 2 [[5]](#ref-5), [[6]](#ref-6); separate screening run 1 [[4]](#ref-4); a priori subset 1; not stated 0. [Concurrent] 0. Known-item recall 1.0 for this review's 3 seeds (the topic table's earlier run: 0.8). Read in full: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [joint-spatial-spectral-feature-space-clustering-for-speech-activity-detection-from-ecog-signals.bib](joint-spatial-spectral-feature-space-clustering-for-speech-activity-detection-from-ecog-signals.bib).

1. <a id="ref-1"></a>Kanas, V. G., Mporas, I., Benz, H. L., Sgarbas, K. N., Bezerianos, A., Crone, N. E. “Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals.” *IEEE Transactions on Biomedical Engineering*, 2014, 61(4), 1241-1250. doi:[10.1109/TBME.2014.2298897](https://doi.org/10.1109/TBME.2014.2298897). Target. Early access January 2014; issue April 2014; PMC author manuscript PMC4005607. [wiki: pmc-4005607-speechad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4005607-speechad/article.md)
2. <a id="ref-2"></a>Matthews, B. A. “Probabilistic Modeling of Neural Data for Analysis and Synthesis of Speech.” *Georgia Institute of Technology, PhD dissertation*, 2012. <https://repository.gatech.edu/items/17aa47ee-38bf-46e7-874c-a225089ba5ce> Prior; deciding prior for M06 (attempted-speech activity detection from intracortical firing rates, EER and DCF, Sec. 4.4.5). [wiki: gatech-matthews-201212-phd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/gatech-matthews-201212-phd/article.md)
3. <a id="ref-3"></a>Stuart, M., Lesaja, S., Shih, J. J., Schultz, T., Manic, M., Krusienski, D. J. “An Interpretable Deep Learning Model for Speech Activity Detection Using Electrocorticographic Signals.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2022, 30, 2783-2792. doi:[10.1109/TNSRE.2022.3207624](https://doi.org/10.1109/TNSRE.2022.3207624). Later; state of the art for M06. [later] [wiki: doi-10.1109-tnsre.2022.3207624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2022.3207624/article.md)
4. <a id="ref-4"></a>Leuthardt, E. C., Gaona, C., Sharma, M., Szrama, N., Roland, J., Freudenberg, Z., et al. “Using the electrocorticographic speech network to control a brain-computer interface in humans.” *Journal of Neural Engineering*, 2011, 8(3), 036004. doi:[10.1088/1741-2560/8/3/036004](https://doi.org/10.1088/1741-2560/8/3/036004). Prior; cited by the target; deciding prior for M06 features and M12 selection (electrode-by-frequency-bin screening run, 0-550 Hz). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans) [wiki: pmc-3701859-ecognetwork](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3701859-ecognetwork/article.md) [wiki: doi-10.1088-1741-2560-8-3-036004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-3-036004/article.md)
5. <a id="ref-5"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; best sensor chosen on scored data with an order-statistic null (M12). [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
6. <a id="ref-6"></a>Kellis, S., Miller, K., Thomson, K., Brown, R., House, P., Greger, B. “Decoding spoken words using local field potentials recorded from the cortical surface.” *Journal of Neural Engineering*, 2010, 7(5), 056007. doi:[10.1088/1741-2560/7/5/056007](https://doi.org/10.1088/1741-2560/7/5/056007). Prior; cited by the target; electrode subset chosen on scored data (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface) [wiki: pmc-2970568-lfpwords](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2970568-lfpwords/article.md)

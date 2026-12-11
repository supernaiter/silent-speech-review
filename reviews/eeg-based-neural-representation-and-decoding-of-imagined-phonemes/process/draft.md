# EEG-based Neural Representation and Decoding of Imagined Phonemes

Ziyue Zhu, Rishan Patel, Merlin Kelly, Emmanuel Garrison-Hooks, Youngjun Cho, Tom Carlson. 2025 IEEE International Conference on Systems, Man, and Cybernetics (SMC), 6899–6904, 2025. [doi:10.1109/SMC58881.2025.11342466](https://doi.org/10.1109/SMC58881.2025.11342466)

## Verdict

At publication, the headline 60.22% (each of 10 naive participants' best of 15 binary phoneme pairs, 10-fold cross-validation) [[1]](#ref-1) sat far below the per-subject best pairs of 86.47% to 99.30% that Min et al. reported in 2016 for imagined vowels with the same pair ranking and 10 × 10-fold cross-validation [[2]](#ref-2), and no later study has reported a higher figure for this setting (Appendix). The class set (M04), the one component the paper changes, is standard: that each participant decodes a different pair best repeats Min et al., and the proposed pre-selection is left to future protocols (§ IV). The evaluation (M12) is behind and undoes the stated conclusion: the headline is a maximum over 15 accuracies per participant, a selection none of the 25 earlier sub-word studies makes its headline (Appendix), yet § IV tests it against 50% chance. The strongest overreach is a 37–70 Hz cluster over all 32 channels, read as speech imagery with no EMG control, while the decoder stops at 44 Hz (§ II.D).

## Against the field, component by component

### M04 Use-time action: per-participant phoneme pairs

**Usual approach:** all 25 earlier scalp-EEG decoders of imagined sub-word units (Appendix) fix one class set in advance for every participant, from one syllable pair [[3]](#ref-3) to five vowels and mute [[2]](#ref-2). The paper screens 15 pairs of six phonemes and argues for each participant's best pair (Abstract, § I).

**State of the art:** Min et al. (2016) ranked all pairs per subject, with best pairs from 86.47% (S1, /a/ vs /i/) to 99.30% (S2, /i/ vs mute) over five subjects [[2]](#ref-2); with a pair fixed before recording and scored online, Bhadra et al. reached 70% after five training days [[3]](#ref-3).

The paper's central observation, that the best pair differs between participants (§ III.B, Fig. 3b), restates the uncited Min et al.: "the pairwise combinations with the highest accuracies (see Table 2) differed in each subject" [[2]](#ref-2). Their 60 channels and 3 s of imagery in 30 voted segments [[2]](#ref-2) differ from 32 channels and 1.5 s here (§ II.A), so the gap to the paper's best participant, 78.57% (§ III.B), says nothing about pair choice. What would be new is the proposed screen that "pre-selects the best phoneme pairs with a small phoneme dictionary before the formal data collection or online sessions" (§ I); the authors defer it to follow-up protocols (§ IV), and no pair here is chosen on one set of trials and scored on another. Phonetic contrast predicts the group results weakly: the best group pair is /b/ vs /i:/ at 54.30% (§ III.B). Verdict: standard.

### M12 Evaluation: best pair chosen on its own test folds

**Usual approach:** none of the 25 earlier studies makes a per-participant maximum over class pairs its headline (Appendix); Min et al., who rank pairs per subject, compare classifiers on accuracies "averaged over all pairwise classifications" [[2]](#ref-2).

**State of the art:** Bhadra et al. (2023), a pair fixed before any data and scored online, 15 participants, 55% rising to 70% over five days [[3]](#ref-3).

The 60.22% takes each participant's highest of 15 ten-fold accuracies (§ II.D, § III.B); § IV calls it "significantly above chance (60.22 %)". With 60 to 100 trials per phoneme (§ II.A), each pair has 120 to 200 trials, and the best of 15 independent pairs with no phoneme information would average roughly 56–58%<!--calc-->. Correlated pairs lower that somewhat; the margin over a selection-matched null is a few points<!--calc-->. The group test for /i:/ vs /u:/ (p = 0.035) is one of 15 uncorrected tests, while the Benjamini–Hochberg correction is applied only within participants (Fig. 3). The corrected result is the one that holds: 30% of participants had at least one pair significantly above chance (§ III.B). Verdict: behind; all 25 earlier studies report a headline that is not a maximum over evaluated pairs, and the best comparable one read, Bhadra et al., fixed its pair before recording [[3]](#ref-3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Phoneme read aloud, then imagined once | Cued imagery trials | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-participant FBCSP-SVM per pair | Per-participant classifiers | – | standard |
| M04 Use-time action | Six phonemes, 15 pairs; best pair per participant | One class set fixed for all (25) | [[2]](#ref-2) (2016): best pair per subject 86.47–99.30% | standard |
| M05 Sensors | 32 gel electrodes, 512 Hz | Multichannel wet EEG | – | standard |
| M06 Processing and decoding | Filter-bank CSP (4–44 Hz), RBF SVM | Hand-crafted features, shallow classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of two phoneme labels | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Cue identity as label | Cue identity | – | standard |
| M12 Evaluation | Best of 15 pairs per participant vs 50% | Accuracy of a pre-fixed class set (25) | [[3]](#ref-3) (2023): fixed pair, online, 70% on day five | behind |
| M13 Device and cost | Offline analysis | Offline | – | not applicable |

## Where the claims outrun the evidence

- The /b/ vs /u:/ cluster at 37–70 Hz over all 32 channels (§ III.A) is read as "distinct speech imagery activities". Gamma at every scalp channel is where muscle activity appears; ICA removed only components above 90% eye or muscle probability (§ II.C.1), and no EMG was recorded. The authors capped the filter bank at 44 Hz "while reducing the muscle artefact" (§ II.D), so cluster and decoder rest on different bands.
- Each trial opens with the phoneme read aloud during the 3.5 s cue (§ II.A); no condition without overt reading rules out residual articulation or auditory memory as the carrier.
- The mean correlation of 0.258 between latent distance and accuracy (§ III.C) is read as the decoder learning "meaningful physiological features" (§ II.C.2), but both use 4–44 Hz power from the same trials, so some correlation is expected without a phoneme code<!--calc-->; 4 of 10 participants are significant (Table II).

## What the field needs next

- M04: run the proposed screen as a protocol, choosing each participant's pair on screening sessions and scoring it on new sessions or online, as Bhadra et al. did with a fixed pair [[3]](#ref-3).
- M12: report the best-of-15 figure against a label-permutation null that repeats the selection, and correct group tests across all 15 pairs.
- M05: add facial and neck EMG to separate the gamma cluster from muscle activity.

## Questions for the authors

- How many trials per pair remained after amplitude rejection, and were folds drawn across sessions?
- What does the best-of-15 accuracy reach with shuffled labels?

## Appendix: literature search

- **M04 / imagined-subword-eeg-class-set-and-pair-selection** (also used for M12). Inclusion rule: decoders that classify imagined, covert or inner speech at the sub-word level (phonemes, vowels, consonants, syllables or phonological categories) from scalp EEG, first public before 2025-04 (prior); 2025-04 to 2026-04 is [concurrent], later is [later]; versions of one study count once; reviews, neural analyses without such a decoder, intracranial recordings, word- or sentence-level class sets and datasets without a sub-word decoder are excluded; decoders the target cites are included. Collection counts: 5,595 unique studies with the slot filled; 75 unique studies from the record keyword pattern, 2 further known items added by identifier, 4 works cited by the target added (all excluded); every candidate given an include or exclude decision. Population after merging versions by title: 25 prior, 3 [concurrent], 3 [later]. Design counts (confirmed, 25 prior): one class set fixed for all participants 25 of 25; class pairs ranked per participant 1 of 25 (Min et al. 2016 [[2]](#ref-2)); headline accuracy a per-participant maximum over class pairs 0 of 25; class set chosen per participant and scored on new data 0 of 25. No [concurrent] or [later] include ranks pairs per participant. Usual design: one class set fixed in advance for every participant, 25 of 25. Coretto et al. 2017, cited by the target for an open vowel and command database, has no record in the collection. Known-item recall 0.67 (2 of 3 seeds; the missed seed, Deng et al. 2010, added by identifier). Read in full or at the matching passage: [[2]](#ref-2), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [eeg-based-neural-representation-and-decoding-of-imagined-phonemes.bib](eeg-based-neural-representation-and-decoding-of-imagined-phonemes.bib).

1. <a id="ref-1"></a>Zhu, Z., Patel, R., Kelly, M., Garrison-Hooks, E., Cho, Y., Carlson, T. “EEG-based Neural Representation and Decoding of Imagined Phonemes.” *2025 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2025, 6899–6904. doi:[10.1109/SMC58881.2025.11342466](https://doi.org/10.1109/SMC58881.2025.11342466). Target; BMI Workshop, SMC 2025, Vienna, 5-8 October 2025; accepted manuscript at UCL Discovery (eprint 10215954) [wiki: doi-10.1109-smc58881.2025.11342466](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-smc58881.2025.11342466/article.md) [wiki: ucl-smc25-1960-phonemes](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ucl-smc25-1960-phonemes/article.md)
2. <a id="ref-2"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md)
3. <a id="ref-3"></a>Bhadra, K., Giraud, A., Marchesotti, S. “Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity.” *Communications Biology*, 2025, 8, 271. doi:[10.1038/s42003-025-07464-7](https://doi.org/10.1038/s42003-025-07464-7). bioRxiv preprint 10.1101/2023.09.11.557181 (2023-09) [wiki: pmc-11842755-bcilearning](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11842755-bcilearning/article.md) [wiki: pmc-pmc11842755](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11842755/article.md) [wiki: biorxiv-2023.09.11.557181](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2023.09.11.557181/article.md)

# A note on decoding elicited and self-generated inner speech

Oiwi Parker Jones, Natalie L. Voets. bioRxiv, 2021. DOI: [10.1101/2021.05.23.445249](https://doi.org/10.1101/2021.05.23.445249)

## Verdict

When it appeared (bioRxiv, 2021) the paper had no matched predecessor: none of the 4 earlier inner-speech decoders in the Appendix was tested on items the participant chose, and its 47% median for three-way consonant or vowel decoding of self-chosen syllables (chance 33.33%, majority-class baseline 38%) [[1]](#ref-1) is still the only above-chance non-invasive result in that condition; a [later] EEG study of its paradigm reached 23.2% for five words against 20% chance [[2]](#ref-2), and [later] intracortical work could not accurately decode complete free-form sentences [[3]](#ref-3). Testing a decoder trained only on cued covert reading and repeating on self-chosen inner speech is ahead as a first demonstration; the closest priors transferred from overt or mimed speech to cued covert speech [[4]](#ref-4), [[5]](#ref-5). The other components come from the same group's earlier cued-speech study and are standard. The statistics overstate the transfer: all 48 transfer scores are measured on the same 50 trials, and with those trials as the unit the result misses the paper's own alpha of 0.001 against chance and against the majority baseline<!--calc-->.

## Against the field, component by component

### M04 Use-time action: self-chosen inner speech, decoder trained on cued trials

**Usual approach:** All 4 earlier inner-speech decoders in the search test on items the experimenter presented (Appendix): 2 train and test on one cued task [[6]](#ref-6), [[7]](#ref-7), 2 apply a model from another cued task, reading aloud or miming, to cued covert speech [[4]](#ref-4), [[5]](#ref-5). The paper keeps cued training (1574 trials) but tests on 50 trials in which the participant picked one of 9 syllables under cues held constant across trials and reported it afterwards (Fig. 2).

**State of the art:** No later system beats it on this design. The [later] 2025 study that adopted the paradigm decoded five words at 23.2% (chance 20%) over all 10 EEG sessions of its main participant [[2]](#ref-2); [later] intracortical work in 2025 applied a decoder trained on instructed inner speech to uninstructed thought and recovered some content but no complete, intelligible sentences [[3]](#ref-3).

Verdict: ahead, as a first demonstration; the [concurrent] sEEG system was also evaluated on prompted words only [[8]](#ref-8). The result repeats over 8 leave-one-visit-out training splits and 3 seeds, in one participant and one test session. The design also removes a confound of cued tests: the written syllable is on screen during covert reading, which the authors counter with an occipital mask, and a decoder that transfers to trials with a constant cue (Fig. 2) is decoding no displayed syllable. The motivation is sound: group contrasts [[9]](#ref-9) show where elicited and spontaneous inner speech differ, not whether a multivariate code is shared.

### M12 Evaluation: the test unit behind the significance claims

**Usual approach:** Held-out trials are the unit of test accuracy, as in the paper's own replication analysis, whose 8 folds each hold out a different visit; every transfer score instead comes from a different training run scored on the same 50 self-generated trials.

**State of the art:** –; the 2 later studies with the design (2024-2025, Appendix) give no comparable test.

The 48 transfer scores measure training variability, yet the Wilcoxon tests against chance and the 38% baseline treat them as independent samples. At the 47% median, 47 of 100 pooled predictions give one-sided binomial p of about 0.003 against chance and 0.04 against 38%, neither below the authors' alpha of 0.001<!--calc-->. This undoes the reported p = 1.59e-9 against the majority baseline: with trials as the unit, evidence that transfer beats guessing the most frequent class is moderate. Pooling also hides different majority rates, 36% for consonants and 40% for vowels (Table 2). Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Covert reading and repeating, 9 syllables, 1574 trials | Cued inner speech of presented items | – | standard |
| M02 Training-only supervision | Consonant and vowel labels | Class labels from the cue | – | standard |
| M03 Training and adaptation | Per-participant DNNs, leave-one-visit-out, 3 seeds | Within-participant cross-validation | – | standard |
| M04 Use-time action | Self-chosen syllable under identical cues, 50 trials | Cued test items (4 of 4 prior); self-chosen 0 (0) | [Later] same paradigm, EEG: 23.2% for 5 words, chance 20% [[2]](#ref-2) | ahead |
| M05 Sensors | 7T fMRI, one participant | Taken from the same group's cued-speech study | – | standard |
| M06 Processing and decoding | 4000 voxels, occipital mask, two-layer DNN | Taken from the same group's cued-speech study | – | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | 3 consonants, 3 vowels | One of the cued classes | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cue identity; button-box report | Cue identity | – | standard |
| M12 Evaluation | 48 training runs on one 50-trial set; no trial-level test | Held-out trials as the unit | – | not reported |
| M13 Device and cost | Offline; no data or code statement | Offline analysis | – | not reported |

## Where the claims outrun the evidence

- "Statistically equivalent" to replication rests on p = 0.26 from a difference test, not an equivalence test; transfer spans 24% to 62% against 37.78% to 58.67%, as the authors note (Fig. 4).
- The control is not label-matched: DNNs trained on 1574 cued trials against a linear SVM on 49 self-generated trials; its 32% shows that 49 trials are too few, which the authors concede [[1]](#ref-1).
- One participant with about 8 hours of practice on the same 9 syllables chose among them; the authors list the single subject and the small phoneme set as limitations [[1]](#ref-1). This is closer to cued imagery than to spontaneous inner speech.

## What the field needs next

- M12: per-classifier transfer accuracy against its own majority baseline, with a label-permutation test over the self-generated trials and more than one test session.
- M04: the transfer in several participants with a larger, freely chosen item set.
- M05: the transfer in a recording fast enough for a prosthesis; the [later] EEG attempt stayed at chance [[2]](#ref-2).

## Questions for the authors

- What are the consonant and vowel transfer accuracies separately?
- On how many of the 50 trials were both consonant and vowel correct?
- Could activity from the picking period enter the beta maps of the imagery period?
- Will the data and code be released?

## Appendix: literature search

Window: prior = first public before 2020-11; [concurrent] 2020-11 to 2021-11; [later] after 2021-11. The target was first public on bioRxiv in May 2021; no later version exists. Read in full or at the deciding passage besides the target: Martin et al. 2014, Martin et al. 2016, Arsenault 2017, Nalborczyk et al. 2020, Angrick et al. 2021, Kunz et al. 2025 and Csaky et al. 2025.

- M04, inner-speech-decoder-tested-on-self-generated-content. Inclusion rule: decoders of inner, imagined or covert speech content from any recording (scalp EEG, MEG, fMRI, fNIRS, EMG, ECoG, sEEG, intracortical), from keyword matches for self-generated, spontaneous, freely chosen, uncued or uninstructed inner speech and covert generation in the main text of the whole collection, plus the inner-speech decoders the target cites and a counterexample search for cross-task transfer onto inner speech; reviews, activation or phenomenology studies without a decoder, overt-only and perception-only decoders excluded; versions merged. Slot-filled: 5,595 unique studies; keyword match: 18 unique studies, plus 53 records from main-text keyword matches, 2 decoders cited by the target and 2 from the counterexample search; 75 records (52 unique titles) screened, each included or excluded, unclassified 0. Designs: (A) items chosen by the participant under identical cues, decoder trained only on cued trials; (B) decoder trained on another cued task and applied to cued inner speech; (C) cued inner speech trained and tested on one task; (D) self-composed content reported afterwards, trained and tested on that task. Prior decoders: 4; A 0, B 2 [[4]](#ref-4), [[5]](#ref-5), C 2 [[6]](#ref-6), [[7]](#ref-7). [Concurrent]: 1, B [[8]](#ref-8). [Later]: A 2 [[3]](#ref-3), [[2]](#ref-2), C 4, D 1. The target's other cited decoders (overt syllables and heard vowels, fMRI) are outside the inner-speech population. Known-item recall 1.0 (2 of 2).

## References

Numbered by first citation. BibTeX in the same order and keys: [a-note-on-decoding-elicited-and-self-generated-inner-speech.bib](a-note-on-decoding-elicited-and-self-generated-inner-speech.bib).

1. <a id="ref-1"></a>Parker Jones, O., Voets, N. L. “A note on decoding elicited and self-generated inner speech.” *bioRxiv preprint*, 2021. doi:[10.1101/2021.05.23.445249](https://doi.org/10.1101/2021.05.23.445249). Target. Preprint posted 25 May 2021. [wiki: doi-10.1101-2021.05.23.445249](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.05.23.445249/article.md)
2. <a id="ref-2"></a>Csaky, R., van Es, M. W. J., Parker Jones, O., Woolrich, M. “Towards decoding inner speech from EEG and MEG.” *bioRxiv preprint*, 2025. doi:[10.1101/2025.10.13.682161](https://doi.org/10.1101/2025.10.13.682161). First public April 2024 as Chapter 6 of the first author's DPhil thesis (Oxford ORA); preprint October 2025. Same group as the target. [later] [wiki: doi-10.1101-2025.10.13.682161](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.10.13.682161/article.md) [wiki: arxiv-2510.24733](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.24733/article.md)
3. <a id="ref-3"></a>Kunz, E. M., Abramovich Krasa, B., Kamdar, F., Avansino, D. T., Hahn, N., Yoon, S., et al. “Inner speech in motor cortex and implications for speech neuroprostheses.” *Cell*, 2025, 188(17), 4658-4673.e17. doi:[10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015). bioRxiv October 2024 as 'Representation of verbal thought in motor cortex and implications for speech neuroprostheses'. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses) [wiki: doi-10.1016-j.cell.2025.06.015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.cell.2025.06.015/article.md) [wiki: doi-10.1101-2024.10.04.616375](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.10.04.616375/article.md) [wiki: cell-40816265-innersp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cell-40816265-innersp/article.md) [wiki: pmc-12360486-inner-motor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-inner-motor/article.md) [wiki: pmc-12360486-innercell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innercell/article.md) [wiki: pmc-12360486-innermtrcx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innermtrcx/article.md)
4. <a id="ref-4"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Published 27 May 2014. Cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md)
5. <a id="ref-5"></a>Arsenault, J. S. “What was I thinking? Using multi-voxel pattern analysis to identify shared neural representations between external and internal speech.” *PhD thesis, University of Toronto*, 2017. <https://utoronto.scholaris.ca/bitstreams/6b86bea6-053d-425f-a5bf-3f801441669b/download> Doctoral thesis; Chapter 4 cross-decodes from miming to inner speech. [wiki: oa-W2778189107](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2778189107/article.md)
6. <a id="ref-6"></a>Martin, S., Brunner, P., Iturrate, I., Millán, J. d. R., Schalk, G., Knight, R. T., et al. “Word pair classification during imagined speech using direct brain recordings.” *Scientific Reports*, 2016, 6, 25803. doi:[10.1038/srep25803](https://doi.org/10.1038/srep25803). Published 11 May 2016. Cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/word-pair-classification-during-imagined-speech-using-direct-brain-recordings) [wiki: doi-10.1038-srep25803](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-srep25803/article.md)
7. <a id="ref-7"></a>Nalborczyk, L., Grandchamp, R., Koster, E. H. W., Perrone-Bertolotti, M., Lœvenbruck, H. “Can we decode phonetic features in inner speech using surface electromyography?.” *PLOS ONE*, 2020, 15(5), e0233282. doi:[10.1371/journal.pone.0233282](https://doi.org/10.1371/journal.pone.0233282). Published 27 May 2020. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/can-we-decode-phonetic-features-in-inner-speech-using-surface-electromyography) [wiki: pmc7252628_innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc7252628_innerspeech/article.md)
8. <a id="ref-8"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Published 23 September 2021. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
9. <a id="ref-9"></a>Hurlburt, R. T., Alderson-Day, B., Kühn, S., Fernyhough, C. “Exploring the ecological validity of thinking on demand: neural correlates of elicited vs. spontaneously occurring inner speech.” *PLOS ONE*, 2016, 11(2), e0147932. doi:[10.1371/journal.pone.0147932](https://doi.org/10.1371/journal.pone.0147932). Published 4 February 2016. Group fMRI contrast, no decoder; cited by the target. [wiki: doi-10.1371-journal.pone.0147932](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0147932/article.md)

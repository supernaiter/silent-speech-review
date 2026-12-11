# Deep learning as a tool for neural data analysis: Speech classification and cross-frequency coupling in human sensorimotor cortex

Livezey, Bouchard, Chang · PLOS Computational Biology 15(9): e1007091 · 2019 · [doi:10.1371/journal.pcbi.1007091](https://doi.org/10.1371/journal.pcbi.1007091) · [arXiv:1803.09807](https://arxiv.org/abs/1803.09807)

## Verdict

When it appeared in March 2018 [[1]](#ref-1), this was the first classifier of a 54-57-syllable set from ECoG, at 38.3% for the best of four participants against 23.6% for logistic regression (arXiv v1); the closest earlier result, 36.1% on 24 consonants with LDA [[2]](#ref-2), used another unit set, and no later study reports the task (Appendix), so the journal's 55.1% (Table 1) stands alone. The changed component, the classifier (M06), is ahead as a first demonstration: none of 16 earlier intracranial speech decoders classifies speech units with a neural network; the two earlier shallow networks detected speech [[3]](#ref-3) or regressed pitch [[4]](#ref-4) (Appendix). "Deep" overstates it: each selected network has one hidden layer (S1 Appendix), so depth was never shown to help. Preprocessing moved the numbers more than the classifier did: between preprint and journal, logistic regression on the best participant rose by 21.0 points, twice the final 10.5-point lead of the network<!--calc-->. The 3.92 bits per syllable come from small test folds, and "lower bands add nothing" covers band amplitudes only [[5]](#ref-5) [later].

## Against the field, component by component

### M06 Classifier: one-hidden-layer network against linear decoders

**Usual approach:** Of 16 intracranial speech decoders first public before 2017-09, 14 use a trained linear or probabilistic decoder (Appendix), such as LDA on phonemes in words [[2]](#ref-2) or, from the same group and cortical area, regularized linear decoders of vowel acoustics [[6]](#ref-6); the paper uses a fully connected network chosen from 400 random-search configurations (Materials and methods).

**State of the art:** No later study classifies a 54-57-syllable set (Appendix); the nearest later ECoG unit classifier, a network on 26 silently attempted code words in one participant with paralysis, reaches a median 54.2% (2022) [[5]](#ref-5) [later], an unmatched task.

The baseline is fair, to the authors' credit: logistic regression had the same search with zero hidden layers and beat a linear SVM (10.4%) and LDA (16.0%) (28.0%; Materials and methods). The lead holds in three of four participants (gains over chance 5.9x, 1.6x, 4.3x; 0.8x, not significant, for Subject 2) and for the best exceeds the fold spread, 55.1 ± 2.3% against 44.6 ± 3.2% (Table 1). A nonlinear gain on ECoG speech was not new: a one-hidden-layer network beat linear regression for pitch in 7 of 8 subjects [[4]](#ref-4), while for speech detection an SVM beat a three-layer perceptron, 95.25% against 92.90% [[3]](#ref-3). The paper first shows the gain for many-class speech-unit classification, across participants: ahead (first demonstration), depth untested.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | CV syllables read aloud | Prompted overt units | – | standard |
| M02 Training-only supervision | Class labels | Class labels | – | standard |
| M03 Training and adaptation | Per participant | Per-participant models | – | standard |
| M04 Use-time action | Overt | Overt speech | – | standard |
| M05 Sensors | 256-channel HD-ECoG, vSMC | Clinical or HD-ECoG grids | – | standard |
| M06 Processing and decoding | One-hidden-layer network (282-632 units) from a 400-configuration search, high-gamma input | Trained linear or probabilistic decoder (14) | – | ahead |
| M07 Lexicon and LM | None (closed set) | None for isolated units | – | not applicable |
| M08 Output | 54-57 syllables | Small closed unit sets | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Acoustic CV-transition alignment | Acoustic onset alignment | – | standard |
| M12 Evaluation | 10 random stratified folds, signed-rank tests | Within-participant cross-validation | – | standard |
| M13 Device and cost | Offline, epilepsy monitoring | Offline epilepsy-monitoring studies | – | standard |

## Where the claims outrun the evidence

- Depth. The text never states depth; S1 Table allows one or two hidden layers, and the selected high-gamma networks of all four participants have one, of 282 to 632 units (S1 Appendix); only 5 of 61 configurations, all for lower bands, have two.
- Swapped labels. The Results text assigns 55.1% to logistic regression and 44.6% to deep networks "respectively", the reverse of Table 1, likewise for consonants; the stated 24.0% gain is 23.5% from Table 1<!--calc-->.
- Version drift. The best participant scored 38.3% against 23.6% in arXiv v1 and 55.1% against 44.6% in the journal, after pipeline changes (400 Hz downsampling before re-referencing, high gamma from 70 instead of 75 Hz; Signal processing, Table 1). Logistic regression gained 89% relative, the network 44%<!--calc-->. The journal drops the v1 claim that networks scale better with data (4.9x against 2.5x over chance per 1,000 samples), reporting the slopes as not significantly different.
- Channel capacity. The exact 3.92 bits per syllable maximize mutual information over a test confusion matrix of about 257 trials per fold for Subject 1, about 4.5 per class<!--calc-->, where plug-in estimates are biased upward. The reported approximation gives 2.25 against 0.75 for Mugler et al. (Table 1), yet the Discussion turns the exact value into 75 words per minute.
- Lower bands. The authors limit "only H γ activity ... need be acquired" to "the CV task examined here" (Discussion), but it rests on amplitude envelopes; raw low-frequency signals (0.3-16.67 Hz) beat high gamma in a [later] study, and the combination beat both [[5]](#ref-5).
- Coupling. Active electrodes lie above the amplitude where the fitted correlation-amplitude line crosses zero (Eq. 8-9), so with a positive slope their fitted beta-high-gamma correlation is positive by construction; the effect appears in Subjects 1 and 4 only (Fig. 6C), and the authors note that broadband components remain (Fig. 5 section).

## What the field needs next

- M06: on the public recordings, compare zero, one and several hidden layers under one search.
- M06: add raw low-frequency voltage, not only band amplitudes, to high gamma on the same syllables, as in [[5]](#ref-5) [later].
- M12: split folds by recording block and report shuffle-corrected channel capacity.
- M09: run the network online, the next step the authors name (Discussion).

## Questions for the authors

- Which pipeline change raised logistic regression on Subject 1 from 23.6% to 44.6% between arXiv v1 and the journal?
- What does the option `pm_aug_range: 10` in the S1 Appendix configurations do, and did logistic regression use it?
- Does the beta coupling remain when active electrodes are defined from amplitude alone?

## Appendix: literature search

Prior means first public before 2017-09; [concurrent] 2017-09 to 2018-09; target first public 2018-03 (arXiv:1803.09807v1, 2018-03-26; journal 2019-09-16). Numbers at first public are taken from v1.

- M06, intracranial-speech-unit-nonlinear-network-classifier. Inclusion rule: human studies that decode produced, attempted or imagined speech content or speech activity from intracranial recordings (ECoG, micro-ECoG, sEEG, intracortical arrays); design of interest: nonlinear neural network (one or more hidden layers) against linear, probabilistic or template decoders; listening-only, mapping-only, review and non-speech BCI papers excluded; a study counts under the decoder used for its reported result, and as "network used" when a network is one of several compared; versions and theses reporting the same experiments count once. Counts: 7,345 unique studies slot-filled for M06; 345 unique studies pattern match on the record text (intracranial signal with phoneme, syllable, vowel, consonant or word terms), 496 candidate records, each decided. Prior population: 16 unique studies, taken from the classifier-family topic table and extended from 2017-04 to 2017-09 (one 2017 thesis merged with two counted studies). Per-study labels: trained linear or probabilistic decoder 14 of 16, template 1, power threshold 1; neural-network classifier of speech units 0 of 16; shallow network used at all 2 of 16 (a three-layer perceptron [[3]](#ref-3), a one-hidden-layer network [[4]](#ref-4)). [concurrent]: 5 intracranial speech decoders (Ramsey, Mugler, Ibayashi, Conant, Salari, all 2017-2018), 0 with a network. One cited same-group prior (Bouchard and Chang 2014, EMBC) is absent from the collection and left unclassified. Later syllable-set search: studies naming consonant-vowel syllables with ECoG and studies citing the target; the one later study using the public recordings detects speech onset. Read: [[2]](#ref-2), [[6]](#ref-6), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5). Known-item recall 1.0 (9 of 9 target-cited intracranial decoders in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [deep-learning-as-a-tool-for-neural-data-analysis-speech-classification-and-cross-frequency-coupl.bib](deep-learning-as-a-tool-for-neural-data-analysis-speech-classification-and-cross-frequency-coupl.bib).

1. <a id="ref-1"></a>Livezey, J. A., Bouchard, K. E., Chang, E. F. “Deep learning as a tool for neural data analysis: Speech classification and cross-frequency coupling in human sensorimotor cortex.” *PLOS Computational Biology*, 2019, 15(9), e1007091. doi:[10.1371/journal.pcbi.1007091](https://doi.org/10.1371/journal.pcbi.1007091). arXiv:[1803.09807](https://arxiv.org/abs/1803.09807). Target. Version of record 2019-09-16; first public as arXiv:1803.09807v1 on 2018-03-26. [wiki: doi-10.1371-journal.pcbi.1007091](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pcbi.1007091/article.md) [wiki: pmc-6762206-dlspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6762206-dlspeech/article.md)
2. <a id="ref-2"></a>Mugler, E. M., Patton, J. L., Flint, R. D., Wright, Z. A., Schuele, S. U., Rosenow, J., et al. “Direct classification of all American English phonemes using signals from functional speech motor cortex.” *Journal of Neural Engineering*, 2014, 11(3), 035015. doi:[10.1088/1741-2560/11/3/035015](https://doi.org/10.1088/1741-2560/11/3/035015). Prior; LDA, phonemes within spoken words, ECoG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/direct-classification-of-all-american-english-phonemes-using-signals-from-functional-speech-motor-co) [wiki: pmc-4097188-mugler](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4097188-mugler/article.md) [wiki: doi-10.1088-1741-2560-11-3-035015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-11-3-035015/article.md)
3. <a id="ref-3"></a>Kanas, V. G., Mporas, I., Benz, H. L., Sgarbas, K. N., Bezerianos, A., Crone, N. E. “Joint spatial-spectral feature space clustering for speech activity detection from ECoG signals.” *IEEE Transactions on Biomedical Engineering*, 2014, 61(4), 1241-1250. doi:[10.1109/TBME.2014.2298897](https://doi.org/10.1109/TBME.2014.2298897). Prior; MLP compared with SVM for speech activity detection. [wiki: pmc-4005607-speechad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4005607-speechad/article.md)
4. <a id="ref-4"></a>Chakrabarti, S. “Characterization and decoding of speech representations from the electrocorticogram.” *PhD dissertation, Old Dominion University*, 2015. doi:[10.25777/he41-jj63](https://doi.org/10.25777/he41-jj63). Prior; one-hidden-layer network regressing speech power and pitch from ECoG gamma. [wiki: doi-10.25777-he41-jj63](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.25777-he41-jj63/article.md)
5. <a id="ref-5"></a>Metzger, S. L., Liu, J. R., Moses, D. A., Dougherty, M. E., Seaton, M. P., Littlejohn, K. T., et al. “Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis.” *Nature Communications*, 2022, 13, 6510. doi:[10.1038/s41467-022-33611-3](https://doi.org/10.1038/s41467-022-33611-3). Later; 26 silently attempted code words; HGA, LFS and HGA+LFS compared. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa) [wiki: doi-10.1038-s41467-022-33611-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33611-3/article.md)
6. <a id="ref-6"></a>Bouchard, K. E., Chang, E. F. “Control of spoken vowel acoustics and the influence of phonetic context in human speech sensorimotor cortex.” *Journal of Neuroscience*, 2014, 34(38), 12662-12677. doi:[10.1523/JNEUROSCI.1219-14.2014](https://doi.org/10.1523/JNEUROSCI.1219-14.2014). Prior, same group; regularized linear decoders of vowel acoustics. [wiki: pmc-4166154-vowelvsmc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4166154-vowelvsmc/article.md)

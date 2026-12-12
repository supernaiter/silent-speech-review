# EEG-Based Multiword Imagined Speech Classification for Persian Words

Mohammad Reza Asghari Bejestani, Gholam Reza Mohammad Khani, Vahid Reza Nafisi, Fatemeh Darakeh. BioMed Research International, 2022, article 8333084. DOI: [10.1155/2022/8333084](https://doi.org/10.1155/2022/8333084)

## Verdict

At publication in January 2022 the paper had no shared measure: on private recordings of five participants its six Persian words plus rest score 32.0% (chance 14.3%) with all ten recordings pooled per class and 88.2% when every class comes from a different recording (Table 6) [[1]](#ref-1), beside an earlier 50.1% for three short words recorded in random order (chance 33.3%) [[2]](#ref-2) and a [concurrent] 45.00% for six imagined Spanish words [[3]](#ref-3); today a nested benchmark finds imagined pairs within one category mostly at or near chance, best 62.7% balanced accuracy [[4]](#ref-4) [later]. The decoder, pairwise linear SVMs voting over a normalized 1 Hz spectrum, is standard (Appendix). The evaluation is behind: earlier decoders interleave all classes within each block, while the best mode here draws each class from a different recording (Sec. 2.6), and the paper's own interleaved word pairs are its weakest at 50-60% (Sec. 3.1.2). Table 6 shows that the abstract's claim of results comparable with the best earlier ones does not hold.

## Against the field, component by component

### M12 Evaluation: classification modes and recording blocks

**Usual approach:** Of 5 earlier decoders whose trial order was checked, 4 interleave every class within each recording block (Appendix) [[5]](#ref-5) [[6]](#ref-6) [[7]](#ref-7) [[2]](#ref-2). Here each word sits in one 4-minute test only (Sec. 2.1.3), and the mixed-time mode takes every class from a different record (Sec. 2.6).

**State of the art:** Under subject-specific nested cross-validation, within-category imagined pairs are mostly at or near chance across nine datasets, best 62.7% balanced accuracy (Van Dyck and Van Hulle, 2026) [[4]](#ref-4) [later]; the paper's long-time 59.5% for word pairs is the closest in design, its mixed-time 96.4% is not comparable (Table 6).

The block effect was known. Nguyen et al. summarise that with words in random order "the accuracy dropped to the chance level" [[2]](#ref-2) [[8]](#ref-8), and their blocked reconstruction reached 99.3% for three vowels, which they call "erroneously optimistic" (Sec. 5). Alsaleh reports 71.65% for five words within one block per word and 62.94% once two blocks per word are mixed [[9]](#ref-9), 8.71 points or 12% lower<!--calc-->. The paper's comparison partner, AlSaleh et al. at 87.4% [[10]](#ref-10), also used block recording, and the authors place it in their mixed-time mode (Sec. 4). Verdict behind against the best comparable work: 4 earlier decoders meet the interleaving condition the headline modes lack, with Nguyen et al. read.

The authors see the effect: the weakest pairs are the words "paired into three designed tests" (Sec. 3.1.2), and they conclude "we should not use (too) old EEG data" (Sec. 4). The text reports this honestly; the abstract still presents mixed-time accuracies up to 97.1% (Table 6) as word classification.

### M06 Decoding: spectrum features and pairwise SVM vote

**Usual approach:** Of 31 classified earlier decoders, 17 use hand-crafted features with a shallow classifier and 12 a neural network (Appendix) [[5]](#ref-5) [[2]](#ref-2). The linear kernel stayed at its software default (Sec. 4).

**State of the art:** The recordings are available on request only (Data Availability) and no later decoder reports on them (Appendix); on six imagined Spanish words the [concurrent] figure is 45.00% with 5-fold cross-validation (Lee et al., 2021) [[3]](#ref-3).

Verdict standard. The claim that this feature set and classifier "has not been seen in previous studies" (Sec. 5) rests on resampling the spectrum to 1 Hz bins; no ablation against other features or classifiers is reported (Sec. 4).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent repetition of a heard word, eyes closed | Cued imagined repetition of the prompt | – | standard |
| M02 Training-only supervision | Class labels only | Class labels only | – | standard |
| M03 Training and adaptation | Per-participant models, no adaptation across recordings | Per-participant training | – | standard |
| M04 Use-time action | Offline; six Persian words plus rest; five participants, five sessions | Offline cued imagined speech, closed set of commands | – | standard |
| M05 Sensors | 19-channel wet scalp EEG, 10-20 system, 500 Hz | Scalp EEG, research montage | – | standard |
| M06 Processing and decoding | Normalized spectrum, 1 Hz bins, 19 channels; pairwise linear SVMs, majority vote | Hand-crafted features with a shallow classifier, of 31 classified earlier decoders (17) | – | standard |
| M07 Lexicon and LM | None; closed set | None for closed-set classification | – | not applicable |
| M08 Output | One of seven class labels, or Unknown on a tie | One class label per trial | – | standard |
| M09 Confirmation | None; offline | None in offline studies | – | not applicable |
| M10 Correction | None; offline | None in offline studies | – | not applicable |
| M11 Reference construction | Cue identity; rest cue and articulation check not described | Cue identity | – | not reported |
| M12 Evaluation | Monte-Carlo 70/30 splits per participant, three modes; best mode draws each class from a different recording | All classes interleaved within each block, of 5 earlier decoders checked (4) | Within-category pairs near chance, best 62.7% balanced accuracy, nested CV [[4]](#ref-4) [later] | behind |
| M13 Device and cost | Offline; real-time aim, no timing given | Offline analysis | – | not reported |

## Where the claims outrun the evidence

- Word identity is not separated from recording time: in every mode pairs recorded apart score higher than pairs recorded together (Secs. 3.1.2, 3.2.1, 3.3.1), and two recordings of the same seven classes are "almost completely separated" (Sec. 3.3.3, Fig. 22(b)).
- Methods were chosen after "many (hundreds in some cases) possible substitutions" (Sec. 4), with no held-out selection data reported.
- Word versus rest reaches 95.7% (Table 6), but the rest cue and any articulation check are not described, although the recorder has an EMG channel (Sec. 2.1.1).
- The novelty claim for Persian words (Sec. 5) sits beside the group's 2020 two-word study [[11]](#ref-11) and a 2021 study of Persian imagined words (ref. 29), both same-group priors (Appendix).

## What the field needs next

- M12: record all words interleaved, test on held-out recordings, and report within-test and across-test word pairs side by side.
- M11: monitor silent articulation with the EMG channel and describe the rest cue.

## Questions for the authors

- What did participants hear on rest instances?
- Which data selected the parameters of Table 2 (ref. 29)?
- What do across-test word pairs reach when testing on records unused in training?
- Which test gave p < 0.05 (Sec. 4), and over which unit?

## Appendix: literature search

Window: prior = first public before 2021-07; [concurrent] 2021-07 to 2022-07; [later] after 2022-07 (version of record, 19 January 2022; no earlier version). Population for both topics: 46 prior scalp-EEG decoders of imagined, covert or subvocalized speech into a closed set, versions merged by title: 31 with a record, labelled study by study, and 15 cited by the target without a record (unclassified; among them Porbadnigk et al. 2009, AlSaleh et al. 2018 and 2 same-group papers). Excluded: reviews, perception-only, continuous-sentence decoding, subject identification, MEG, intracranial recordings and the target's non-decoder references. [Concurrent]: 11 decoders, from Lee et al. 2021-07 to Tripathi 2022-03. Known-item recall: 7 of 22 decoders or decoder datasets cited by the target have a record (0.318); the other 15 are added as unclassified.

- M06, imagined-speech-eeg-word-classification. Inclusion rule: the population above; design compared: hand-crafted features with a shallow non-network classifier versus a neural-network classifier. Slot-filled: 7,345 unique studies; keyword matches (main text): 167 unique studies. Prior designs (of 31): shallow 17; neural network 12; both compared 2. Target: pairwise SVMs over a normalized 1 Hz spectrum. Read at the matching passage: [[5]](#ref-5), [[2]](#ref-2), [[3]](#ref-3).
- M12, imagined-speech-class-order-and-test-split. Inclusion rule: the same population; design compared: whether every scored pair of classes was recorded interleaved within one block, or classes come from different blocks or recordings. Slot-filled: 6,960 unique studies; keyword matches: 7 unique studies. Trial order checked for 5 priors: all classes interleaved 4; block and interleaved designs compared 1 [[9]](#ref-9); classes drawn from different recordings by design 0; order not established for the other 26. Read at the matching passage: [[2]](#ref-2), [[9]](#ref-9), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [eeg-based-multiword-imagined-speech-classification-for-persian-words.bib](eeg-based-multiword-imagined-speech-classification-for-persian-words.bib).

1. <a id="ref-1"></a>Asghari Bejestani, M. R., Mohammad Khani, G. R., Nafisi, V. R., Darakeh, F. “EEG-Based Multiword Imagined Speech Classification for Persian Words.” *BioMed Research International*, 2022, 2022, 8333084. doi:[10.1155/2022/8333084](https://doi.org/10.1155/2022/8333084). Target. Version of record, 19 January 2022. [wiki: doi-10.1155-2022-8333084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2022-8333084/article.md) [wiki: pmc-8791746-persian](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8791746-persian/article.md) [wiki: pmc-8791746-persianwords](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8791746-persianwords/article.md) [wiki: pmc8791746-persian](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc8791746-persian/article.md)
2. <a id="ref-2"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; classes shown in random order; blocked reconstruction at 99.3%; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
3. <a id="ref-3"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363-1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Concurrent; 45.00% on six imagined Coretto words, 5-fold cross-validation; cited by the target (ref. 22). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
4. <a id="ref-4"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; nested cross-validation benchmark over nine imagined-speech datasets. [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
5. <a id="ref-5"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). Prior; vowels and mute sound in random order; cited by the target (ref. 12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md) [wiki: pmc-5206788-kumar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-kumar/article.md)
6. <a id="ref-6"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; pseudo-random task order. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
7. <a id="ref-7"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior; pseudorandom trial order. [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
8. <a id="ref-8"></a>Porbadnigk, A., Wester, M., Calliess, J., Schultz, T. “EEG-based Speech Recognition - Impact of Temporal Effects.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS)*, 2009. doi:[10.5220/0001554303760381](https://doi.org/10.5220/0001554303760381). Prior; block versus random word order; cited by the target (ref. 24).
9. <a id="ref-9"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *PhD thesis, University of Sheffield*, 2019. <https://openalex.org/W2975100131> Prior; one block per word against mixed blocks (Sec. 5.3.3). [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)
10. <a id="ref-10"></a>AlSaleh, M., Moore, R., Christensen, H., Arvaneh, M. “Examining Temporal Variations in Recognizing Unspoken Words Using EEG Signals.” *2018 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2018. doi:[10.1109/SMC.2018.00173](https://doi.org/10.1109/SMC.2018.00173). Prior; block recording; cited by the target (ref. 32) at 87.4%.
11. <a id="ref-11"></a>Asghari Bejestani, M. R., Mohammadkhani, G. R., Gorgin, S., Nafisi, V. R., Farahani, G. R. “Classification of EEG Signals for Discrimination of Two Imagined Words.” *Signal and Data Processing (Journal of Signal and Data Processing)*, 2020, 17(2), 120. doi:[10.29252/jsdp.17.2.120](https://doi.org/10.29252/jsdp.17.2.120). Prior, same group; cited by the target (ref. 30).

# Handwriting Imagery EEG Classification based on Convolutional Neural Networks

Yang H, Ouyang G. arXiv preprint, 2025. [arXiv:2509.03111](https://arxiv.org/abs/2509.03111)

## Verdict

At first public (September 2025) its best fold of 22.44% over 26 imagined letters, chance 3.85% [[1]](#ref-1), had no earlier imagined-handwriting result to beat; the nearest scalp EEG letter decoders used executed writing, 44.04% for 26 air-written letters [[2]](#ref-2) and 33.10% Top-1 for 26 stylus-written letters [[3]](#ref-3). Today the highest figure for 26 imagined letters is 89.83%, [concurrent], with each letter recorded as one block [[4]](#ref-4); with the letter cue separated from the imagery, a [concurrent] study reaches 28.758% over 4 letters at 25% chance [[5]](#ref-5). The paradigm (M04) is ahead by design: none of 5 earlier scalp EEG letter decoders classifies letters from motor imagery of writing (Appendix). The four adapted CNNs (M06) are standard. The evaluation (M12) is behind: each fold's result is the best epoch on its held-out bin and Table 1 reports the maximum of 10 folds, where 4 of 5 earlier letter decoders report means (Appendix), so "around 20%" is a ceiling set on test data, not a baseline. The visual response to the letter cue lies inside the classifier window (Sec. 2.2).

## Against the field, component by component

### M04 Use-time action: motor imagery of writing 26 letters

**Usual approach:** Executed writing: 4 of 5 earlier scalp EEG letter decoders record letters written with a pen, a finger or in the air [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7), [[3]](#ref-3); the fifth uses visual imagery [[8]](#ref-8) (Appendix). Here participants imagine writing each letter for 3 s after a 200-ms cue (Sec. 2.1).

**State of the art:** 89.83% over 26 imagined letters plus rest (2025, [concurrent]), one block per letter [[4]](#ref-4); with the cue separated from the imagery, 28.758% over 4 letters at 25% chance (2025, [concurrent]) [[5]](#ref-5).

Ahead by design: no earlier study in the population classifies a letter set from imagined handwriting with scalp EEG (Appendix); imagined writing appeared before only as one class of a binary motor-imagery command [[9]](#ref-9), [[10]](#ref-10). The gain over executed writing is the absence of movement, not accuracy.

The design does not isolate the imagery. The cue onset is the imagery onset and the epoch runs from 0 to 1600 ms after it (Sec. 2.1, Sec. 2.2), so letter-specific visual responses lie inside every window. The authors concede "the technical possibility of contamination from sensory processing" and cite similarity persisting after 300 ms (Sec. 4), an argument about trial averages, not about what the CNNs used. A prior semantic-decoding study found categories decodable during cue presentation at up to 71.3% but not during the mental task [[11]](#ref-11), and the [concurrent] imagined-handwriting study inserts a blank and a fixation cross between letter and writing cue [[5]](#ref-5).

### M12 Evaluation: best epoch on the held-out fold, best of 10 folds

**Usual approach:** A mean: 4 of 5 earlier letter decoders report a mean over folds or participants, or every participant [[2]](#ref-2), [[3]](#ref-3), [[8]](#ref-8), [[6]](#ref-6) (Appendix); NeuroAiR also validates on 20% of each training fold, apart from the test fold [[2]](#ref-2). Here training stops when held-out accuracy stops improving, its peak is the fold's result, and architecture changes were kept when they raised it (Sec. 2.4).

**State of the art:** On 26 executed letters, 33.10% ± 11.54% Top-1, a mean over subject-sessions (2025) [[3]](#ref-3), and 44.04% averaged over folds and participants (2023) [[2]](#ref-2); no later study of 26 imagined letters in random order gives a comparable mean (Appendix).

Epoch, fold and architecture are all chosen on the test bins (Sec. 2.4; Table 1 caption). This undoes two stated conclusions: that the result establishes "a baseline for future research" (Abstract), and that it is "more than five times the chance level" (Sec. 4), a ratio that holds only for the 22.44% maximum<!--calc-->. For Subjects 2 to 4 the best single fold of any model is 12.05%, 9.36% and 9.62% (Table 1), and the text gives no mean (Sec. 3.3; Fig. 4; Supplementary Table 1). The authors call the maxima an "upper limit" (Sec. 3.3), candid about intent, but the limit is set on test data. Behind against the best comparable work read [[2]](#ref-2), with the condition met by 4 of 5 earlier decoders (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued trials, 26 letters in random order, 10 sessions | Cued imagery trials | – | standard |
| M02 Training-only supervision | None | None | – | standard |
| M03 Training and adaptation | One model per participant, 10-fold | Supervised training per participant | – | standard |
| M04 Use-time action | Imagined writing of 26 capital letters; cue onset is imagery onset | Executed writing of letters, 4 of 5 (4) | 89.83% over 26 letters plus rest, one block per letter [[4]](#ref-4) | ahead |
| M05 Sensors | 24-channel scalp EEG, 250 Hz | Scalp EEG | – | standard |
| M06 Processing and decoding | Four existing CNNs, shorter kernels | CNN on EEG epochs | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | One of 26 letters per trial | Single label | – | standard |
| M09 Confirmation | No online session | None | – | not applicable |
| M10 Correction | No online session | None | – | not applicable |
| M11 Reference construction | Cued letter as label | Cue as label | – | standard |
| M12 Evaluation | Best epoch on held-out fold; maximum of 10 folds | Mean over folds or participants, 4 of 5 (4) | 33.10% Top-1 mean, 26 executed letters [[3]](#ref-3) | behind |
| M13 Device and cost | Offline analysis | Offline decoding | – | not applicable |

## Where the claims outrun the evidence

- "This study marks the first attempt to decode non-invasive EEG associated with handwriting imagery" (Abstract) holds against the population (Appendix), yet Sec. 1 presents refs. 14 and 23 as attempts "to decode handwriting imagery using non-invasive scalp recording"; ref. 14 is executed writing from the same senior author [[6]](#ref-6) and ref. 23 is visual imagery [[8]](#ref-8).
- "The first one that lays down the foundation of non-invasive EEG-based brain-to-text BCI" (Sec. 4) ignores the P300 and SSVEP spellers the paper itself calls brain-to-text BCIs (Sec. 1) and earlier scalp EEG letter decoders [[6]](#ref-6), [[2]](#ref-2), [[3]](#ref-3).

## What the field needs next

- M04: a delayed go cue after the letter disappears, as the authors propose (Sec. 4) and as [[5]](#ref-5) uses, with a cue-period-only control [[11]](#ref-11).
- M12: the released data (Data availability) re-scored with selection inside the training folds, whole sessions held out, and mean ± SD per participant.

## Questions for the authors

- What is the mean accuracy over the 10 folds per participant and model at an epoch chosen without the held-out bin?
- How much accuracy remains when the epoch starts after 300 ms, or when whole sessions are held out?
- Which hyperparameter values were searched per architecture?

## Appendix: literature search

Dating: target first public 2025-09 (arXiv 2509.03111 v1, 2025-09-03); prior before 2025-03, [concurrent] 2025-03 to 2026-03, [later] after 2026-03.

**M04, eeg-imagined-handwriting-letter-decoder.** Inclusion rule: decoders that classify letters or characters from scalp EEG recorded while a person writes them (stylus, finger or air), imagines writing them, or visually imagines them, first public before 2025-03; design compared: motor imagery of writing a letter set versus executed writing or visual imagery. Imagined writing of one character used as a binary motor-imagery command is not a character decoder; intracortical and ECoG handwriting decoders, speech imagery of letters, perception of displayed letters, fMRI, datasets without a decoder and reviews are excluded; versions count once. Counts: 5,595 slot-filled (unique studies); 38 keyword matches (unique studies) plus 28 records found only by a main-text search for handwriting, air-writing or writing-imagery terms with EEG, and 7 records added by citation search, each with a decision. Population: 5 prior decoders [[6]](#ref-6), [[8]](#ref-8), [[2]](#ref-2), [[7]](#ref-7), [[3]](#ref-3); [concurrent] [[5]](#ref-5), [[4]](#ref-4) and a Chinese Pinyin speller (doi:10.1016/j.eswa.2025.129999); [later] [[12]](#ref-12) and a 2026 Chinese stroke and Pinyin data set; excluded as binary command paradigms [[10]](#ref-10), [[9]](#ref-9). Usual design: executed writing, 4 of 5 (confirmed, each read at the paradigm passage); visual imagery 1 of 5; motor imagery of writing 0 of 5. Read: [[3]](#ref-3) Experimental protocol, [[10]](#ref-10) Sec. 2.2, [[2]](#ref-2) Sec. II, [[7]](#ref-7) Experimental Paradigm, [[6]](#ref-6) and [[8]](#ref-8) abstracts, [[11]](#ref-11) Abstract (prior); [[4]](#ref-4) Abstract (state of the art, [concurrent]); [[5]](#ref-5) Sec. 2.1 and Sec. 3.1 ([concurrent]). Known-item recall: 1.0 (5 of 5 seeds).

**M12, eeg-letter-decoder-accuracy-reporting.** Inclusion rule: the M04 population; design compared: a mean over folds, sessions or participants (or every participant) with selection data kept apart from the test data, versus the maximum over folds of the best-epoch accuracy on the held-out fold. Counts: 6,960 slot-filled (unique studies); 38 keyword matches (unique studies). Usual design: a mean or every participant, 4 of 5 (confirmed): [[2]](#ref-2) Sec. II, [[3]](#ref-3) Results, [[8]](#ref-8) Abstract, [[6]](#ref-6) Abstract; [[7]](#ref-7) unclassified on this point. None of the 4 reports a maximum over folds; [[2]](#ref-2) alone states validation data apart from the test fold. Known-item recall: 1.0 (4 of 4 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [handwriting-imagery-eeg-classification-based-on-convolutional-neural-networks.bib](handwriting-imagery-eeg-classification-based-on-convolutional-neural-networks.bib).

1. <a id="ref-1"></a>Yang, H., Ouyang, G. “Handwriting Imagery EEG Classification based on Convolutional Neural Networks.” *arXiv preprint*, 2025. arXiv:[2509.03111](https://arxiv.org/abs/2509.03111). arXiv 2509.03111 v1 (2025-09-03) [wiki: arxiv-2509.03111](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.03111/article.md)
2. <a id="ref-2"></a>Tripathi, A., Gupta, A., Prathosh, A. P., Muthukrishnan, S. P., Kumar, L. “NeuroAiR: Deep Learning Framework for Airwriting Recognition From Scalp-Recorded Neural Signals.” *IEEE Transactions on Instrumentation and Measurement*, 2024, 73, 1-13. doi:[10.1109/TIM.2024.3381720](https://doi.org/10.1109/TIM.2024.3381720). arXiv:[2308.03555](https://arxiv.org/abs/2308.03555). First public as arXiv 2308.03555 v1 (2023-08-07)
3. <a id="ref-3"></a>Jiang, X., Zhou, J., Duan, Y., Zhao, Z., Chang, Y., Do, T., et al. “Neural Spelling: A Spell-Based BCI System for Language Neural Decoding.” *IEEE Transactions on Biomedical Engineering*, 2026. doi:[10.1109/TBME.2026.3691322](https://doi.org/10.1109/TBME.2026.3691322). arXiv:[2501.17489](https://arxiv.org/abs/2501.17489). First public as arXiv 2501.17489 v1 (2025-01-29) [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-spelling-a-spell-based-bci-system-for-language-neural-decoding) [wiki: doi-10.1109-tbme.2026.3691322](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tbme.2026.3691322/article.md)
4. <a id="ref-4"></a>Sen, O., Soni, R., Virmani, D., Parekh, A., Lehman, P., Jena, S., et al. “A low-latency neural inference framework for real-time handwriting recognition from EEG signals on an edge device.” *Scientific Reports*, 2025, 15, 41040. doi:[10.1038/s41598-025-24972-y](https://doi.org/10.1038/s41598-025-24972-y). arXiv:[2510.19832](https://arxiv.org/abs/2510.19832). First public as arXiv 2510.19832 v1 (2025-10-07) [concurrent] [wiki: doi-10.1038-s41598-025-24972-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-24972-y/article.md) [wiki: arxiv-2510.19832](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.19832/article.md) [wiki: pmc-12635066-eeg-handwrite](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12635066-eeg-handwrite/article.md) [wiki: pmc-12635066-eeghandw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12635066-eeghandw/article.md) [wiki: pmc-12635066-lowlat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12635066-lowlat/article.md)
5. <a id="ref-5"></a>Ravishankar, S., Zajzon, N., de Sa, V. “Decoding Imagined Handwriting from EEG.” *arXiv preprint*, 2025. arXiv:[2503.11202](https://arxiv.org/abs/2503.11202). [concurrent]
6. <a id="ref-6"></a>Pei, L., Ouyang, G. “Online recognition of handwritten characters from scalp-recorded brain activities during handwriting.” *Journal of Neural Engineering*, 2021, 18(4), 046070. doi:[10.1088/1741-2552/ac01a0](https://doi.org/10.1088/1741-2552/ac01a0).
7. <a id="ref-7"></a>Crell, M. R., Müller-Putz, G. R. “Handwritten character classification from EEG through continuous kinematic decoding.” *Computers in Biology and Medicine*, 2024, 182, 109132. doi:[10.1016/j.compbiomed.2024.109132](https://doi.org/10.1016/j.compbiomed.2024.109132). First public as bioRxiv 10.1101/2024.04.26.591369 (2024-04)
8. <a id="ref-8"></a>Ullah, S., Halim, Z. “Imagined character recognition through EEG signals using deep convolutional neural network.” *Medical & Biological Engineering & Computing*, 2021, 59(5), 1167-1183. doi:[10.1007/s11517-021-02368-0](https://doi.org/10.1007/s11517-021-02368-0).
9. <a id="ref-9"></a>Qiu, Z., Allison, B. Z., Jin, J., Zhang, Y., Wang, X., Li, W., et al. “Optimized Motor Imagery Paradigm Based on Imagining Chinese Characters Writing Movement.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2017, 25(7), 1009-1017. doi:[10.1109/TNSRE.2017.2655542](https://doi.org/10.1109/TNSRE.2017.2655542).
10. <a id="ref-10"></a>Tong, J., Xing, Z., Wei, X., Yue, C., Dong, E., Du, S., et al. “Towards Improving Motor Imagery Brain-Computer Interface Using Multimodal Speech Imagery.” *Journal of Medical and Biological Engineering*, 2023, 43(3), 216-226. doi:[10.1007/s40846-023-00798-9](https://doi.org/10.1007/s40846-023-00798-9). [wiki: doi-10.1007-s40846-023-00798-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s40846-023-00798-9/article.md)
11. <a id="ref-11"></a>Rybář, M., Poli, R., Daly, I. “Using data from cue presentations results in grossly overestimating semantic BCI performance.” *Scientific Reports*, 2024, 14, 28003. doi:[10.1038/s41598-024-79309-y](https://doi.org/10.1038/s41598-024-79309-y). [wiki: doi-10.1038-s41598-024-79309-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-79309-y/article.md) [wiki: pmc-11564751-semover](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11564751-semover/article.md) [wiki: pmc-11564751-cue-inflation](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11564751-cue-inflation/article.md)
12. <a id="ref-12"></a>Soni, R., Sen, O., Chatterjee, B. “Supervised Cross-Subject Adaptation and Low-Latency Confidence-Aware Trie Decoding for EEG-Based Imagined Handwriting Recognition.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-10911750/v1](https://doi.org/10.21203/rs.3.rs-10911750/v1). [later] [wiki: rs-10911750-xsadapt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-10911750-xsadapt/article.md) [wiki: rs-10911750-eeg-handwriting-trie](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-10911750-eeg-handwriting-trie/article.md) [wiki: rs-10911750-handwrieeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-10911750-handwrieeg/article.md)

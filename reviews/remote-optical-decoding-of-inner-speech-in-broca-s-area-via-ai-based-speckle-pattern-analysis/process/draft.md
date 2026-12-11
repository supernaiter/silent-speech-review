# Remote optical decoding of inner speech in Broca's area via AI-based speckle pattern analysis

Natalya Segal, Moshe Bar, Daniel Rubinstein, Sergey Agdarov, Yafim Beiderman, Yevgeny Beiderman, Zeev Zalevsky. Journal of Physics: Photonics 8, 035025, 2026. [doi:10.1088/2515-7647/ae869f](https://doi.org/10.1088/2515-7647/ae869f)

## Verdict

This is the first inner-speech decoder that senses at a distance from the head (Appendix), and its 95.7% on 40 ms inputs (98.18% after 1 s) for silent "yes" against "no" [[1]](#ref-1) sits far above the best earlier yes/no result, 69.3% online from scalp EEG [[2]](#ref-2); no later work outside the same group has repeated it (Appendix). The figures are not like-for-like: the earlier study interleaves answers and tests in a later session; here each 20 s recording holds one answer and testing stays in the same session. The laser-speckle sensing (M05) is ahead as a design; the self-supervised encoder (M06) is standard, its effect unmeasured (Tables 2 and 4). The evaluation (M12) is behind and undoes the paper's reading of its main control: forehead recordings said to show "below-chance classification, supporting the cortical origin of the signal" have an area under the curve of 0.00 to 0.10 in 6 of 10 participants (Table 1), near-perfect separation with the sign reversed<!--calc-->. The paper shows that yes- and no-recordings differ, not that the difference is inner speech in Broca's area.

## Against the field, component by component

### M05 Sensors: remote laser speckle over the language cortex

**Usual approach:** contact sensors on scalp or skin (mostly EEG) in 78 of 120 earlier inner-speech decoders, implanted electrodes in 24, fMRI or MEG in 18 (Appendix). The paper uses a 532 nm laser spot and a defocused camera about 20 cm from the head at 1000 fps.

**State of the art:** for yes/no, 69.3% online from scalp EEG (2018) [[2]](#ref-2). The same group's [concurrent] and [later] speckle preprints decode heard speech over Wernicke's area, not inner speech [[3]](#ref-3), [[4]](#ref-4).

None of the 120 earlier inner-speech decoders senses at a distance (Appendix). The closest prior, the group's speckle decoder of comprehensible against incomprehensible heard speech [[5]](#ref-5), decodes a perception state, as the paper says (§ 1). M05 is ahead by design. The verdict is on the arrangement, not its source: a blood-flow route is proposed (§ 3), but no brain or blood-flow signal is recorded alongside.

### M06 Decoder: self-supervised video encoder and boosted trees

**Usual approach:** a per-participant linear classifier (support vector machine or regularised LDA) on hand-crafted channel features in 3 of 3 earlier yes/no decoders [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7). The paper pretrains a masked video autoencoder on nine other participants and fits boosted trees on calibration embeddings.

**State of the art:** 69.3% online EEG (2018) [[2]](#ref-2); no earlier yes/no decoder uses a pretrained representation (Appendix).

No supervised model is trained on the same split (Tables 2 and 4), so the encoder's share of 95.7% is unmeasured; subject 10's pretraining length was changed after test results (69.81% to 88.13%, § 2.1). M06 is standard.

### M12 Evaluation: one answer per recording, and the forehead control

**Usual approach:** 3 of 3 earlier yes/no decoders interleave the answers in pseudorandom or random order and test online in later blocks or sessions [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7). Here each 20 s recording repeats one answer (§ 4.3), test recordings follow calibration in the same session (§ 4.4), and the order of yes- and no-recordings is not reported.

**State of the art:** 69.3% online, interleaved, later session (2018) [[2]](#ref-2).

One class per block is a known confound: for five imagined words Alsaleh obtained 71.65% within one block per word against 62.94% with two blocks mixed, attributing it to temporal correlation [[8]](#ref-8). Table 1 gives forehead values of 0.00 for subjects 6, 7 and 10 and 0.08 to 0.10 for subjects 1, 2 and 9, and 1.00 for subject 3; the authors flag subjects 3 and 4 (§ 2.4) but read the mean of 0.29 as "below-chance separability". A value near 0 means the scores separate the answers almost perfectly, inverted<!--calc-->. The 40 ms argument (§ 3) points the same way: a blood-flow mechanism (§ 3) does not fit inside 40 ms, while a difference held through a whole recording would be visible in any 40 ms window<!--calc-->. M12 is behind the three earlier yes/no decoders (best comparable work: the online EEG study [[2]](#ref-2)), and this undoes the cortical-origin conclusion.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent repetition of one answer per 20 s recording | Cued covert trials | – | standard |
| M02 Training-only supervision | Class labels; unlabelled pretraining on other participants | Class labels | – | standard |
| M03 Training and adaptation | Pretraining on nine others; per-participant calibration | Per-participant training | – | standard |
| M04 Use-time action | Inner speech of yes or no | Covert yes or no answers | – | standard |
| M05 Sensors | 532 nm laser speckle, camera about 20 cm away | Contact sensors (mostly EEG) (78) | [[2]](#ref-2) (2018): 69.3%, yes vs no, EEG, online | ahead |
| M06 Processing and decoding | Self-supervised video encoder, boosted trees | Hand-crafted features, linear classifier (3) | [[2]](#ref-2) (2018): 69.3%, yes vs no, EEG, online | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Binary yes or no label | Class label | – | standard |
| M09 Confirmation | Offline | Offline or online | – | not applicable |
| M10 Correction | Offline | Offline or online | – | not applicable |
| M11 Reference construction | Instructed word of each recording | Cue identity | – | standard |
| M12 Evaluation | One answer per recording; same-session test; forehead control | Interleaved answers; later-session test (3) | [[2]](#ref-2) (2018): 69.3%, yes vs no, EEG, online | behind |
| M13 Device and cost | Laboratory, head support, eye protection | Laboratory | – | standard |

## Where the claims outrun the evidence

- The abstract's cortical-origin claim rests on forehead recordings that carry the answer with reversed sign (Table 1); with self-reported tongue movement the forehead matched Broca's area (0.990, 95.50%, § 2.4).
- Calibration is 1 min per class in § 2.1 and § 4.4 but 1 min in total in § 4.5; 8 500 test chunks per subject from 5 000 per class (§ 4.3) fits 1 500 chunks removed in total<!--calc-->.
- No earlier yes/no decoder is compared or cited (§ 1, References).
- The authors concede the small cohort, binary vocabulary, untested lighting and a decline after one month in one participant (§ 3).

## What the field needs next

- M12: yes and no cued in random order within each recording, tested on another day.
- M05: rest and non-language-site controls scored sign-free, with concurrent EEG or fNIRS.
- M06: a supervised model on the same calibration split.

## Questions for the authors

- In what order were yes- and no-recordings made in each session?
- What accuracy does a reversed decision rule give on the forehead data?
- Is calibration 1 min per class or in total?
- How do 3180 s of test data (Abstract) relate to the 3 040 one-second samples of Figure 2?

## Appendix: literature search

- **M05 / inner-speech-decoder-sensor-type.** Inclusion rule: decoders or decoding analyses of inner, imagined or covert speech from any sensor, first public in 2024 or earlier (prior); 2025 entries counted separately (month unresolved against the ±6-month window); versions once; reviews, theory papers, behavioural studies, silent-articulation decoders and studies without a decoding result excluded; the target excluded. Collection counts: 7,329 studies with the slot filled; 369 unique studies from the record keyword pattern, 16 further entries from a main-text keyword search for laser or secondary speckle, 2 known items added; every candidate decided. Prior population: 120 unique studies; sensor labels: contact sensors on scalp or skin 78, implanted electrodes 24, fMRI or MEG 18, remote sensing 0. 2025, month unresolved: 59 studies, remote sensing 0. 2026: 80 studies, remote sensing 0 outside the same group. The 16 speckle keyword matches were read at the matching passage; none is an inner-speech decoder except the target versions, and two are same-group heard-speech decoders [[3]](#ref-3), [[4]](#ref-4). Known-item recall 0.33 (1 of 3; the two fNIRS yes/no decoders were added). Read: [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7).
- **M06 / inner-speech-yes-no-decoder-features.** Inclusion rule: the M12 population (yes/no inner-speech decoders, 3 prior works). Design counts (confirmed): hand-crafted features with a linear classifier 3 of 3; representation pretrained without labels on other participants 0 of 3. Known-item recall 1.0 (3 seeds).
- **M12 / inner-speech-yes-no-class-order-and-control-site.** Inclusion rule: decoders whose classes are the answers yes and no (thought, covertly rehearsed or repeated), any sensor, first public before 2025-07 (prior); versions once; studies that only mention an earlier yes/no study, reviews, motor or spatial imagery used as a yes/no code, and datasets without a decoder excluded. Collection counts: 6,960 studies with the slot filled; 7 unique studies from the record keyword pattern and 19 further entries from a main-text keyword search, each decided. Prior population: 3 works (one thesis holding offline EEG, online EEG and hybrid studies). Design counts (confirmed): classes interleaved within each run 3 of 3; one class per recording 0 of 3; test on later blocks or sessions 3 of 3; movement channel analysed 2 of 3. Deciding prior outside the population: Alsaleh 2019 on block order [[8]](#ref-8). Known-item recall 1.0 (3 seeds). Read: [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8).

## References

Numbered by first citation. BibTeX in the same order and keys: [remote-optical-decoding-of-inner-speech-in-broca-s-area-via-ai-based-speckle-pattern-analysis.bib](remote-optical-decoding-of-inner-speech-in-broca-s-area-via-ai-based-speckle-pattern-analysis.bib).

1. <a id="ref-1"></a>Segal, N., Bar, M., Rubinstein, D., Agdarov, S., Beiderman, Y., Beiderman, Y., et al. “Remote optical decoding of inner speech in Broca's area via AI-based speckle pattern analysis.” *Journal of Physics: Photonics*, 2026, 8, 035025. doi:[10.1088/2515-7647/ae869f](https://doi.org/10.1088/2515-7647/ae869f). Target; Research Square preprint doi:10.21203/rs.3.rs-8703722/v1 posted 2026-01-30; received 2026-02-13, published 2026-07-27 [wiki: doi-10.1088-2515-7647.ae869f](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-2515-7647.ae869f/article.md) [wiki: preprint-rs-8703722](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/preprint-rs-8703722/article.md) [wiki: doi-10.21203-rs.3.rs-8703722-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-8703722-v1/article.md)
2. <a id="ref-2"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
3. <a id="ref-3"></a>Segal, N., Bar, M., Rubinstein, D., Krapovnytskyi, Y., Agdarov, S., Beiderman, Y., et al. “Contactless optical decoding of cortical language responses via region-transferable speckle dynamics.” *Research Square (preprint)*, 2026. doi:[10.21203/rs.3.rs-9141990/v1](https://doi.org/10.21203/rs.3.rs-9141990/v1). [concurrent] [wiki: doi-10.21203-rs.3.rs-9141990-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9141990-v1/article.md)
4. <a id="ref-4"></a>Segal, N., Rubinstein, D., Bar, M., Krapovnytskyi, Y., Agdarov, S., Beiderman, Y., et al. “Non-contact optical decoding of multiple cortical language and auditory response states in Wernicke's area.” *Research Square (preprint)*, 2026. doi:[10.21203/rs.3.rs-10789510/v1](https://doi.org/10.21203/rs.3.rs-10789510/v1). [later] [wiki: doi-10.21203-rs.3.rs-10789510-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-10789510-v1/article.md)
5. <a id="ref-5"></a>Segal, N., Kalyuzhner, Z., Agdarov, S., Beiderman, Y., Beiderman, Y., Zalevsky, Z. “AI-powered remote monitoring of brain responses to clear and incomprehensible speech via speckle pattern analysis.” *Journal of Biomedical Optics*, 2025, 30(6), 067001. doi:[10.1117/1.JBO.30.6.067001](https://doi.org/10.1117/1.JBO.30.6.067001). Prior, same group; cited by the target as [21]
6. <a id="ref-6"></a>Rezazadeh Sereshkeh, A., Yousefi, R., Wong, A. T., Chau, T. “Online classification of imagined speech using functional near-infrared spectroscopy signals.” *Journal of Neural Engineering*, 2019, 16, 016005. doi:[10.1088/1741-2552/aae4b9](https://doi.org/10.1088/1741-2552/aae4b9). arXiv:[1809.00395](https://arxiv.org/abs/1809.00395). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/online-classification-of-imagined-speech-using-functional-near-infrared-spectroscopy-signals) [wiki: arxiv-1809.00395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.00395/article.md)
7. <a id="ref-7"></a>Chaudhary, U., Xia, B., Silvoni, S., Cohen, L. G., Birbaumer, N. “Brain-Computer Interface-Based Communication in the Completely Locked-In State.” *PLoS Biology*, 2017, 15(1), e1002593. doi:[10.1371/journal.pbio.1002593](https://doi.org/10.1371/journal.pbio.1002593). [wiki: pmc-5283652-clisfnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5283652-clisfnirs/article.md)
8. <a id="ref-8"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *PhD thesis, University of Sheffield*, 2019. <https://etheses.whiterose.ac.uk/24588/> [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)

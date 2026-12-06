# Speech Synthesis from Stereotactic EEG using an Electrode Shaft Dependent Multi-Input Convolutional Neural Network Approach

Angrick, Ottenhoff, Goulis, Colon, Wagner, Krusienski, Kubben, Schultz, Herff · 2021 43rd Annual International Conference of the IEEE EMBC, 6045-6048 · 2021 · [doi:10.1109/EMBC46164.2021.9629711](https://doi.org/10.1109/EMBC46164.2021.9629711)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt reading, 100 Dutch utterances | Overt speech |  | ● Standard (Prompted reading aloud.) |
| M02 Teacher signal | 40 log-mel of own audio | Paired-audio target |  | ● Standard (Same target as the group's DenseNet.) |
| M03 Train / calibrate | Per participant | Per participant |  | ● Standard (No seeds or validation set reported.) |
| M04 Use-time act | Overt, offline | Overt speech |  | ● Standard (Open-loop data only.) |
| M05 Sensing | Depth sEEG, clinical placement | Surface ECoG (of 8 intracranial prior) | 5 of 8 | ● Standard (Group's earlier sEEG synthesis is prior and uncited.) |
| M06 Decoding | One CNN branch per shaft, merged | Flat channel vector (of 11 prior) | 10 of 11 | ● Standard (The authors trace the design to their own CNN; effect not isolated.) |
| M07 Runtime aids | None | None |  | – Not applicable (Direct spectrogram regression.) |
| M08 Output | Griffin-Lim, 8 iterations | Mixed vocoders |  | ● Standard (Same inversion as the group's earlier work.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No interaction.) |
| M10 Correction | Offline | Offline |  | – Not applicable (No interaction.) |
| M11 Eval reference | Simultaneous audio | Recorded audio |  | ● Standard (Laptop microphone at 48 kHz.) |
| M12 Evaluation | Per-bin r vs time-swap null | Decoder-level null (of 11 prior) | 7 of 11 | ● Standard (Null matches the field; score includes pauses; no intelligibility test.) |
| M13 Hardware & limits | Clinical sEEG, offline | Clinical monitoring, offline |  | ● Standard (Feasibility only.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the sensor (M05), depth sEEG where 5 of 8 earlier intracranial synthesizers used surface ECoG, and the decoder input (M06), one convolutional branch per shaft where 10 of 11 earlier neural synthesizers used a flat channel vector (Appendix). Both are standard: the group had already synthesized speech from sEEG [[2]](#ref-2), uncited although the Abstract says deep activity "has therefore not been harnessed for speech-related BCIs", and the authors derive the network from their own earlier CNN [[3]](#ref-3) (Section I). No ablation isolates the branch structure, so its claimed protection against "influences from unrelated brain areas" (Section I) is untested. The evaluation (M12) is standard, a decoder-level null as in 7 of 11 earlier decoders (Appendix), here a retrained time swap, but scored over whole runs with pauses, which drove a [concurrent] same-group linear baseline [[4]](#ref-4). Its "on par" with ECoG claim has no ECoG number (Section IV); later work on other cohorts found a small PCC gap but none in STOI+ [[5]](#ref-5). What stands is above-chance offline reconstruction from clinical sEEG in five patients; the authors call the audio not yet intelligible (Section IV).

## Against the field, component by component

### M05 Sensors: depth sEEG shafts

**Usual approach:** Of 8 prior intracranial acoustic decoders, 5 use surface ECoG (one with added depth contacts [[6]](#ref-6)) [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), 2 intracortical arrays [[11]](#ref-11), [[12]](#ref-12) and 1 depth sEEG, the group's own [[2]](#ref-2) (pattern match, designs checked in text, Appendix).

**State of the art:** Chen et al. (2025) [later] compare electrode types in one pipeline but different cohorts: nine sEEG-only participants reach a mean PCC of 0.798 against 0.825 for 43 with 64-contact ECoG grids (P = 0.035), while STOI+ and MCD do not differ significantly (subject-specific, offline, 50 English words) [[5]](#ref-5). The target's Dutch sentences have no matched value.

The earlier sEEG study reached r = 0.62 ± 0.15 for one participant reading 100 Dutch words [[2]](#ref-2); the target's five average 0.654 (inference), range 0.43 to 0.80 (Sec. III), on sentences, so no change is shown. Three [concurrent] same-group sEEG synthesizers exist [[13]](#ref-13), [[14]](#ref-14), [[4]](#ref-4). Verdict: standard.

### M06 Processing and decoding: one convolutional branch per shaft

**Usual approach:** Of 11 prior acoustic decoders from neural recordings, 10 feed a flat channel vector and 1, the group's DenseNet, a grid-shaped 3D input [[8]](#ref-8); branches per electrode group: 0 of 11, excluding the group's own [[3]](#ref-3), which the target calls the model for its design (Sec. I) (pattern match, Appendix).

**State of the art:** Chen et al. (2025) [later] replace grid-based operations with electrode coordinates, so one decoder takes "any electrode layout" [[5]](#ref-5) (0.798 sEEG-only PCC). The target rebuilds its network per patient (Sec. III).

No single-input CNN, linear or grid-style baseline runs on the same data. The best comparable work, the group's linear sEEG decoder at 0.62 [[2]](#ref-2), lies inside the target's range, and a [concurrent] recurrent model reports "up to 0.8" on three sEEG participants without shaft branches [[13]](#ref-13). Verdict: standard: the authors trace the design to [[3]](#ref-3) (Sec. I), and its effect is not isolated.

### M12 Evaluation: time-swap null over the whole run

**Usual approach:** 7 of 11 earlier decoders (7 of 8 intracranial) score an acoustic metric against a decoder-level null; the group's DenseNet [[8]](#ref-8) and sEEG study [[2]](#ref-2) retrain on time-swapped audio, as the target does 60 times per participant (Sec. III); 2 of 11 add listener tests [[9]](#ref-9), [[10]](#ref-10) (pattern match, designs checked in text, Appendix).

**State of the art:** Berezutskaya et al. (2023) [later] score r, VAD match and STOI against a data-shift null with an original-audio ceiling, and run listener identification (HD ECoG, five subjects, 12 overt words) [[15]](#ref-15).

The null matches the field, but each run is scored whole (Sec. III), with a 1-s pause after each utterance (Sec. II-A), and the [concurrent] same-group dataset paper finds its linear baseline's correlations "mostly driven by the accurate reconstruction of speech versus silence" [[4]](#ref-4). Chance appears only as bars (Fig. 2A); no intelligibility test is run. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt reading, 100 Dutch utterances | Overt speech | – | standard |
| M02 Training-only supervision | 40 log-mel of own audio | Paired-audio target | – | standard |
| M03 Training and adaptation | Per participant | Per participant | – | standard |
| M04 Use-time action | Overt, offline | Overt speech | – | standard |
| M05 Sensors | Depth sEEG, clinical placement | Surface ECoG (of 8 intracranial prior) (pattern match 5) | [[5]](#ref-5) (2025): PCC 0.798 sEEG vs 0.825 ECoG; STOI+ no gap | standard |
| M06 Processing and decoding | One CNN branch per shaft, merged | Flat channel vector (of 11 prior) (pattern match 10) | [[5]](#ref-5) (2025): any-layout input; PCC 0.798, sEEG | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Griffin-Lim, 8 iterations | Mixed vocoders | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Simultaneous audio | Recorded audio | – | standard |
| M12 Evaluation | Per-bin r vs time-swap null | Decoder-level null (of 11 prior) (pattern match 7) | [[15]](#ref-15) (2023): r, VAD, STOI vs null; listener test | standard |
| M13 Device and cost | Clinical sEEG, offline | Clinical monitoring, offline | – | standard |

## Where the claims outrun the evidence

- The Abstract's "has therefore not been harnessed for speech-related BCIs" exceeds the Introduction's "very limited attention", which cites sEEG perception decoding (Sec. I); the group's sEEG synthesis, first public 2020-12, did so [[2]](#ref-2). Contact sites are not given, so deep contributions are not shown; the authors call for that work (Sec. IV, p. 6048).
- The claim of results "on par with previous results using ECoG recordings" (Sec. IV, p. 6048) gives no ECoG value or matched protocol; later cohort comparisons partly support it [[5]](#ref-5).
- Fold construction is not stated (Sec. III, p. 6048). If folds split frames within utterances, neighbouring frames with 200 ms of context each side (Sec. II-B) straddle training and test (inference).

## What the field needs next

- M06: shaft branches against single-input CNN, linear and grid-style models on the same data, with seeds.
- M05: per-contact anatomy with each contact's decoding contribution.
- M12: correlation on speech frames only, printed chance values, and STOI or listener identification.

## Questions for the authors

- Were the five folds contiguous blocks of utterances or shuffled frames?
- How many shafts and contacts did each patient have, and where?
- Which loss, and how many seeds?
- What were the chance correlations per participant?

## Appendix: literature search

Prior means first public before 2021-05; [concurrent] 2021-05 to 2022-05 (target first public 2021-11). All three topics use one population, acoustic reconstruction from neural recordings during speech production (perception, text-only and classify-then-play excluded, versions once), the classified population of the published synthesis tables redrawn at 2021-05: 11 prior, 8 intracranial.

- M05, intracranial-synthesis-electrode-type (published table, reused and appended). Inclusion rule: intracranial members of the population, classified by the electrode type feeding the decoder (surface ECoG, depth sEEG, intracortical array); mixed implants count under the type the decoder uses. Counts: 7,329 unique studies slot-filled for M05; 180 unique studies pattern match. Prior intracranial: 8; surface ECoG 5, intracortical 2, depth sEEG 1 [[2]](#ref-2) (pattern match, designs checked in text). [Concurrent] sEEG: 3, all same group [[13]](#ref-13), [[14]](#ref-14), [[4]](#ref-4). Read: [[2]](#ref-2), [[6]](#ref-6); state of the art [[5]](#ref-5).
- M06, neural-speech-synthesis-decoder (published table, reused and appended). Inclusion rule: the population above, classified by how the decoder input is structured across electrodes (flat channel vector, grid-shaped convolutional input, separate branches per electrode group merged later). Counts: 7,345 unique studies slot-filled for M06; 179 unique studies pattern match. Prior: 11 [[11]](#ref-11), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[6]](#ref-6), [[12]](#ref-12), [[2]](#ref-2) and three scalp-EEG decoders; flat vector 10, grid-shaped 1, branches per group 0 (pattern match, designs checked in text). [[3]](#ref-3) (Neurocomputing, online 2019-02, same group) is not among the 11; the target calls its design similar (Sec. I). Read: [[8]](#ref-8), [[2]](#ref-2); state of the art [[5]](#ref-5). Known-item recall 1.0.
- M12, neural-speech-synthesis-null-reference (published table, reused and appended). Inclusion rule: the same population, classified by whether the spectrogram metric is scored against a decoder-level null; listener tests counted separately; a listener-test chance threshold alone does not count. Counts: 6,960 unique studies slot-filled for M12; 179 unique studies pattern match. Prior: the same 11; decoder-level null 7 of 11 (7 of 8 intracranial), retrained time-swap 2, listener tests 2 (pattern match, designs checked in text). Read: [[8]](#ref-8), [[2]](#ref-2), [[4]](#ref-4); state of the art [[15]](#ref-15).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Angrick, M., Ottenhoff, M., Goulis, S., Colon, A. J., Wagner, L., Krusienski, D. J., et al. “Speech Synthesis from Stereotactic EEG using an Electrode Shaft Dependent Multi-Input Convolutional Neural Network Approach.” *2021 43rd Annual International Conference of the IEEE Engineering in Medicine & Biology Society (EMBC)*, 2021, 6045-6048. doi:[10.1109/EMBC46164.2021.9629711](https://doi.org/10.1109/EMBC46164.2021.9629711). Target. Version of record (IEEE); conference held 2021-10-31 to 2021-11-04. [wiki: doi-10.1109-embc46164.2021.9629711](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-embc46164.2021.9629711/article.md)
2. <a id="ref-2"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Prior, same group (bioRxiv 2020-12); sEEG speech synthesis, open and closed loop; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
3. <a id="ref-3"></a>Angrick, M., Herff, C., Johnson, G., Shih, J., Krusienski, D., Schultz, T. “Interpretation of convolutional neural networks for speech spectrogram regression from intracranial recordings.” *Neurocomputing*, 2019, 342, 145-151. doi:[10.1016/j.neucom.2018.10.080](https://doi.org/10.1016/j.neucom.2018.10.080). Prior, same group; the target names it as the basis of its multi-input design (Sec. I, ref. [15]).
4. <a id="ref-4"></a>Verwoert, M., Ottenhoff, M. C., Goulis, S., Colon, A. J., Wagner, L., Tousseyn, S., et al. “Dataset of Speech Production in intracranial Electroencephalography.” *Scientific Data*, 2022, 9, 434. doi:[10.1038/s41597-022-01542-9](https://doi.org/10.1038/s41597-022-01542-9). Concurrent, same group (bioRxiv 2022-04); sEEG dataset with linear baseline. [concurrent] [wiki: doi-10.1038-s41597-022-01542-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01542-9/article.md) [wiki: doi-10.1101-2022.04.05.487183](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.04.05.487183/article.md) [wiki: pmc-9307753-spproddata](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9307753-spproddata/article.md)
5. <a id="ref-5"></a>Chen, J., Chen, X., Wang, R., Le, C., Khalilian-Gourtani, A., Jensen, E., et al. “Transformer-based neural speech decoding from surface and depth electrode signals.” *Journal of Neural Engineering*, 2025, 22(1), 016017. doi:[10.1088/1741-2552/adab21](https://doi.org/10.1088/1741-2552/adab21). Later (bioRxiv 2024-03); coordinate-based input for any layout; sEEG-only and ECoG-grid results in one pipeline. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transformer-based-neural-speech-decoding-from-surface-and-depth-electrode-signals) [wiki: doi-10.1088-1741-2552-adab21](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-adab21/article.md) [wiki: pmc-11773629-swintw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11773629-swintw/article.md) [wiki: doi-10.1101-2024.03.11.584533](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.03.11.584533/article.md) [wiki: pmc-10980022-satrans-decode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10980022-satrans-decode/article.md)
6. <a id="ref-6"></a>Angrick, M., Herff, C., Johnson, G., Shih, J., Krusienski, D., Schultz, T. “Speech Spectrogram Estimation from Intracranial Brain Activity Using a Quantization Approach.” *Proc. Interspeech 2020*, 2020, 2777-2781. doi:[10.21437/Interspeech.2020-2946](https://doi.org/10.21437/Interspeech.2020-2946). Prior, same group; grid, strip and depth contacts treated as ECoG. [wiki: isca-angrick20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-angrick20_interspeech/article.md)
7. <a id="ref-7"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Prior; ECoG linear regression. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md) [wiki: pmc-4034498-overtcovert](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-overtcovert/article.md) [wiki: pmc-4034498-spectemp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-spectemp/article.md)
8. <a id="ref-8"></a>Angrick, M., Herff, C., Mugler, E., Tate, M. C., Slutzky, M. W., Krusienski, D. J., et al. “Speech synthesis from ECoG using densely connected 3D convolutional neural networks.” *Journal of Neural Engineering*, 2019, 16(3), 036019. doi:[10.1088/1741-2552/ab0c59](https://doi.org/10.1088/1741-2552/ab0c59). Prior, same group (bioRxiv 2018-11); ECoG DenseNet with grid-shaped input and retrained time-swap null. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-ecog-using-densely-connected-3d-convolutional-neural-networks) [wiki: doi-10.1088-1741-2552-ab0c59](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ab0c59/article.md) [wiki: pmc-6822609-3dcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6822609-3dcnn/article.md) [wiki: doi-10.1101-478644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-478644/article.md)
9. <a id="ref-9"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568(7753), 493-498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). Prior; ECoG bLSTM decoders, electrode-shuffle null, listener transcription. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md) [wiki: pmc-9714519-speechsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9714519-speechsynth/article.md)
10. <a id="ref-10"></a>Herff, C., Diener, L., Angrick, M., Mugler, E., Tate, M. C., Goldrick, M. A., et al. “Generating natural, intelligible speech from brain activity in motor, premotor, and inferior frontal cortices.” *Frontiers in Neuroscience*, 2019, 13, 1267. doi:[10.3389/fnins.2019.01267](https://doi.org/10.3389/fnins.2019.01267). Prior, same group; ECoG unit selection, randomized null, listener test. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generating-natural-intelligible-speech-from-brain-activity-in-motor-premotor-and-inferior-frontal-co) [wiki: doi-10.3389-fnins.2019.01267](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2019.01267/article.md)
11. <a id="ref-11"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A wireless brain-machine interface for real-time speech synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). Prior; intracortical formant synthesis. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md)
12. <a id="ref-12"></a>Wilson, G. H., Stavisky, S. D., Willett, F. R., Avansino, D. T., Kelemen, J. N., Hochberg, L. R., et al. “Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus.” *Journal of Neural Engineering*, 2020, 17(6), 066007. doi:[10.1088/1741-2552/abbfef](https://doi.org/10.1088/1741-2552/abbfef). Prior; intracortical arrays; speech synthesis added in the journal version (online 2020-11-11). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-english-from-intracortical-electrode-arrays-in-dorsal-precentral-gyrus) [wiki: doi-10.1088-1741-2552-abbfef](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abbfef/article.md) [wiki: pmc-8293867-dorsal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8293867-dorsal/article.md)
13. <a id="ref-13"></a>Kohler, J., Ottenhoff, M. C., Goulis, S., Angrick, M., Colon, A. J., Wagner, L., et al. “Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework.” *Neurons, Behavior, Data analysis, and Theory*, 2022, 6(1). doi:[10.51628/001c.57524](https://doi.org/10.51628/001c.57524). arXiv:[2111.01457](https://arxiv.org/abs/2111.01457). Concurrent, same group (arXiv 2021-11); sEEG recurrent encoder-decoder. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthesizing-speech-from-intracranial-depth-electrodes-using-an-encoder-decoder-framework) [wiki: arxiv-2111.01457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01457/article.md)
14. <a id="ref-14"></a>Angrick, M., Ottenhoff, M., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Towards Closed-Loop Speech Synthesis from Stereotactic EEG: A Unit Selection Approach.” *ICASSP 2022 - 2022 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 1296-1300. doi:[10.1109/ICASSP43922.2022.9747300](https://doi.org/10.1109/ICASSP43922.2022.9747300). Concurrent, same group; sEEG unit selection toward closed loop. [concurrent] [wiki: doi-10.1109-icassp43922.2022.9747300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp43922.2022.9747300/article.md)
15. <a id="ref-15"></a>Berezutskaya, J., Freudenburg, Z. V., Vansteensel, M. J., Aarnoutse, E. J., Ramsey, N. F., van Gerven, M. A. J. “Direct speech reconstruction from sensorimotor brain activity with optimized deep learning models.” *Journal of Neural Engineering*, 2023, 20(5), 056010. doi:[10.1088/1741-2552/ace8be](https://doi.org/10.1088/1741-2552/ace8be). Later (bioRxiv 2022-08); state of the art for M12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/direct-speech-reconstruction-from-sensorimotor-brain-activity-with-optimized-deep-learning) [wiki: doi-10.1088-1741-2552-ace8be](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ace8be/article.md) [wiki: pmc-10510111-berezutskaya](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10510111-berezutskaya/article.md) [wiki: pmc-10510111-recon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10510111-recon/article.md)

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
- [`components/M05/intracranial-synthesis-electrode-type.csv`](../../components/M05/intracranial-synthesis-electrode-type.csv): M05 topic "intracranial-synthesis-electrode-type", every candidate paper with its decision (7329 slot-filled, 180 pattern match, usual design in 10, 6 read in full)
- [`components/M06/neural-speech-synthesis-decoder.csv`](../../components/M06/neural-speech-synthesis-decoder.csv): M06 topic "neural-speech-synthesis-decoder", every candidate paper with its decision (7345 slot-filled, 179 pattern match, usual design in 12, 4 read in full)
- [`components/M12/neural-speech-synthesis-null-reference.csv`](../../components/M12/neural-speech-synthesis-null-reference.csv): M12 topic "neural-speech-synthesis-null-reference", every candidate paper with its decision (6960 slot-filled, 179 pattern match, usual design in 9, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/) (2021). Tattoo-like electrodes (M05) and 10-h wear tests (M13) are standard; 92.64% on 110 words is tenfold CV, no participant count or held-out session (M12, behind); all-weather rests on 4-8 word subsets.
- [Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication](../decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication/) (2021). Metric-learning decoder (M06) and word addition (M03) are standard: the authors' 2020 Siamese+k-NN did the former, cited work the latter; the spectral input's own effect is unquantified.
- [EMA2S: An End-to-End Multimodal Articulatory-to-Speech System](../ema2s-an-end-to-end-multimodal-articulatory-to-speech-system/) (2021). Speech-latent target (M02) has a 2017 precedent and small, mixed gains with no spread reported; spectrogram-loss-only end-to-end loses to WORLD (M06); a preference test replaces listener transcription (M12).
- [High-performance brain-to-text communication via handwriting](../high-performance-brain-to-text-communication-via-handwriting/) (2021). Attempted handwriting (M04) is a new text-entry action, shown in one participant; label timing (M02) and decoder (M06) are standard and untested against alternatives.
- [Neuroprosthesis for decoding speech in a paralyzed person with anarthria](../neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria/) (2021). Sentence decoding from a person who cannot speak holds for 50 words and one participant; the decoder is standard for 2021, and an LM restricted to the test vocabulary drives the gain.
- [Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity](../real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi/) (2021). Closed-loop sEEG word synthesis (M06) and audible-to-imagined transfer (M04) are standard; one participant; imagined output gets no word-content test (M12 behind Martin 2014).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

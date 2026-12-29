# Moving beyond the motor cortex: A brain-wide evaluation of target locations for intracranial speech neuroprostheses

Maxime Verwoert, Maarten C. Ottenhoff, Simon Tousseyn, Johannes P. van Dijk, Pieter L. Kubben, Christian Herff. Cell Reports 44(9), 116241 (2025). [doi:10.1016/j.celrep.2025.116241](https://doi.org/10.1016/j.celrep.2025.116241); preprint [doi:10.1101/2024.11.29.626019](https://doi.org/10.1101/2024.11.29.626019)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt reading of 100 Dutch words or sentences | Cued overt reading |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Speech/silence frame labels from audio | Audio-derived labels |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Per-participant LDA, 10-fold CV | Per-participant fit |  | ● Standard (Unchanged.) |
| M04 Use-time act | Overt speech only | Overt speech |  | ● Standard (No mimed or imagined block.) |
| M05 Sensing | sEEG, 30 participants, 3,249 contacts; tissue and gyral-sulcal comparisons | No tissue or depth comparison | 13 of 13 | ● Standard (3 of 18 priors compare categories; gyral-sulcal test new and null; largest depth-only cohort.) |
| M06 Decoding | 70-170 Hz envelope, 200 ms causal history, LDA | Linear classifier on high-gamma |  | ● Standard (Unchanged.) |
| M07 Runtime aids | None | None |  | – Not applicable (Binary detection.) |
| M08 Output | Speech or silence per 10 ms frame | Speech/silence detection |  | ● Standard (Unchanged.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Audio energy threshold | Audio-derived reference |  | ● Standard (Unchanged.) |
| M12 Evaluation | Balanced accuracy, 52.44% shuffle threshold; no self-hearing control, no contamination test reported for P11-P30 | No such control | 10 of 10 | ▼ Behind (7 of 18 priors had a control, 4 sharing authors with the target.) |
| M13 Hardware & limits | Clinical sEEG, epilepsy patients | Clinical implants |  | ● Standard (Unchanged.) |

</details>

## Verdict

At first public (2024-12) the headline, speech detected above a 52.44% threshold in all 30 participants at 60.13% to 93.79% balanced accuracy [[1]](#ref-1), had no matched prior result: the same metric, balanced accuracy of speech activity detection from depth contacts, was reported on another 7-participant cohort and only in figures [[2]](#ref-2), and the nearest later result, above 90% peak in 4 participants, scores discretized epochs [[3]](#ref-3). The gain is scale among depth-only cohorts, 30 participants against at most 12 in the 15 earlier ones with a stated size, though a mixed grid-and-depth cohort was larger (52) [[4]](#ref-4) (Appendix); grey against white matter and cortical against subcortical had already been compared [[5]](#ref-5), [[6]](#ref-6), so the recording-site component (M05) is standard, and the one new test, gyral against sulcal, is null. The evaluation (M12) is behind: the group's 2022 test found no acoustic pickup in P01-P10 on the same hardware [[7]](#ref-7), so pickup is unlikely, but no condition separates producing speech from hearing one's own voice. In another cohort, auditory-screened channels mostly decoded overt but not mouthed or imagined speech (more than 35, 7 and 3 of 40) [[2]](#ref-2); that leaves unsupported the Abstract's naming of Heschl's gyrus among the best targets for people who cannot speak, a question the authors raise themselves (§Discussion). The case for "reaching the sulcal depth" (Abstract) rests on the regional ranking and the 2-of-12 precentral contrast (§Discussion), not on the gyral-sulcal tests, which are null.

## Against the field, component by component

### M05 Sensors: brain-wide depth contacts compared across tissue categories

**Usual approach:** Of 18 depth-electrode speech decoders first public before 2024-06, 13 compare no tissue or depth categories, 3 do (grey against white matter [[5]](#ref-5); cortical against subcortical [[6]](#ref-6), [[8]](#ref-8)) and 2 are unclassified (Appendix). The paper departs by pooling 30 participants and adding a gyral-against-sulcal test that none of the 16 classifiable studies runs (Appendix).

**State of the art:** [later] Nearest result (2026), different protocol: speech-state detection from four participants' sEEG, above 90% peak accuracy, with cortical-plus-subcortical models generally better than either alone [[3]](#ref-3).

Sulcal contacts were known to carry speech: central-sulcus contacts in the group's single-participant decoder [[9]](#ref-9), and "multiple sulcal and gyral sites" across eight participants [[10]](#ref-10). The weak subcortical result (t(51) = 9.20 below cortical, global scale) is a 70-170 Hz result with few subcortical channels per participant, as the authors concede (§Results; §Discussion); Wu et al. found subcortical signals better for tone [[6]](#ref-6). Verdict: standard. The cohort is the largest depth-only one with a stated size (30 against at most 12; Appendix), but its comparisons were in the field and the new one is null.

### M12 Evaluation: overt speech without a contamination or self-hearing control

**Usual approach:** 10 of the 18 earlier depth-electrode decoders evaluate overt speech without a control; 7 have one: a contamination test in 5 [[11]](#ref-11), [[12]](#ref-12), [[7]](#ref-7), [[13]](#ref-13), [[2]](#ref-2), an auditory-channel screen in 1 [[2]](#ref-2), a silent or imagined condition in 4 [[9]](#ref-9), [[11]](#ref-11), [[2]](#ref-2) (Meng 2021 by its title); categories overlap; 1 is unclassified (Appendix). The paper is with the 10.

**State of the art:** The best comparable control is the group's own (2022): on P01-P10, same setup and features, no significant audio-neural correlation in any participant [[7]](#ref-7).

The first public version reports neither a contamination test for P11-P30 nor any self-hearing control (§Methods to §Discussion). Self-hearing matters more than pickup here: the top region is right Heschl's gyrus (§Results). The authors raise the perception overlap (§Discussion) and concede that their continuous analysis does not separate signals before and after articulation (§Discussion), so the peak just before alignment (Fig. 4F) does not settle it. Verdict: behind the best comparable work, on the missing screen or silent condition (7 of 18 earlier studies had a control, 4 sharing authors with the target).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt reading of 100 Dutch words or sentences | Cued overt reading | – | standard |
| M02 Training-only supervision | Speech/silence frame labels from audio | Audio-derived labels | – | standard |
| M03 Training and adaptation | Per-participant LDA, 10-fold CV | Per-participant fit | – | standard |
| M04 Use-time action | Overt speech only | Overt speech | – | standard |
| M05 Sensors | sEEG, 30 participants, 3,249 contacts; tissue and gyral-sulcal comparisons | No tissue or depth comparison (13) | – | standard |
| M06 Processing and decoding | 70-170 Hz envelope, 200 ms causal history, LDA | Linear classifier on high-gamma | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Speech or silence per 10 ms frame | Speech/silence detection | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Audio energy threshold | Audio-derived reference | – | standard |
| M12 Evaluation | Balanced accuracy, 52.44% shuffle threshold; no self-hearing control, no contamination test reported for P11-P30 | No such control (10) | [[7]](#ref-7) (2022): contamination test, same P01-P10, none found | behind |
| M13 Device and cost | Clinical sEEG, epilepsy patients | Clinical implants | – | standard |

## Where the claims outrun the evidence

- "Sulci regions ... yielded decoding results on-par with gyral locations" (§Conclusion) is a failure to reject (p = 0.51, 0.82, 0.78 across scales, §Results), with no equivalence margin.
- "We showed that white matter contacts provided strong decoding accuracy" (§Conclusion) sits beside the authors' caveat that shaft re-referencing spreads cortical signal into white-matter contacts (§Discussion) and a significant grey-white difference at the shaft scale (p = 0.025, §Results).
- The significant-channel percentages behind the regional consistency ranking (Fig. 3C-D) rest on a null that scores shuffled labels against the original labels (§Methods), which ignores temporal autocorrelation; a circular-shift or block permutation would test it.

## What the field needs next

- M12: the same map with a per-participant contamination test and a listen-back block, participants hearing their own recorded speech, to separate production from self-hearing.
- M04 and M05: the map repeated with mimed and imagined speech [[2]](#ref-2).

## Questions for the authors

- Was the contamination test run on P11-P30, as on P01-P10, and does the journal version add one?
- How many significant Heschl's gyrus and insular contacts respond to hearing speech without speaking?
- What threshold do circularly shifted labels give?

## Appendix: literature search

Population for both topics: human decoders of produced, attempted, mimed or imagined speech that read depth electrodes (sEEG shafts or depth microwires, alone or with grids); reviews, perception or listening studies, mapping without a speech decoder, non-speech decoders, surface-only and intracortical-array studies excluded; versions and reports of one cohort merged by real title. Target first public 2024-12 (bioRxiv, 2024-12-03); prior = first public before 2024-06; [concurrent] = 2024-06 to 2025-06; [later] after. Candidates: 618 unique studies (905 records) by keyword match on intracranial-signal and speech-unit terms, plus the target's references; every candidate decided (records: include 28, not prior 393, excluded 483, target 1). Prior population: 18 unique studies, 16 with source text; cohort sizes stated for 17 of 18: depth-only cohorts 1 to 12 participants (15 studies; largest Du-IN, 12), mixed grid-and-depth cohorts 13 (Proix et al. [[11]](#ref-11)) and 52 (Chen et al. [[4]](#ref-4), 9 of them sEEG-only); [concurrent] depth-electrode decoders include the group's whole-brain reconstruction study and Tankus et al. 2024 (both cited by the target). Of the target's 55 references, 5 are depth-electrode speech decoders in the population (Soroush 2023, Thomas 2023, Meng 2021, Verwoert 2022, Angrick 2021), 10 are surface or intracortical speech decoders (excluded), 2 are non-speech white-matter and sulcal decoding precedents (Li 2021, Bouton 2021), and the rest decode no speech.

- M05 intracranial-speech-recording-site. Inclusion rule: the population above; design compared: a decoding comparison between tissue or depth categories (grey against white matter, relative depth, cortical against subcortical, gyral against sulcal); listing contributing regions is not a comparison. Counts: slot-filled 7,329; pattern match 618 (unique studies). Designs (of 18): no category comparison 13; category comparison 3 (Soroush 2021-2023 cohort, Wu 2024, Feng 2023); unclassified 2 (Meng 2021 and Thomas 2023, design not stated in their abstracts or titles). Gyral against sulcal: 0 of 16. Whole-collection keyword search, main text, for gyral and sulcal terms within 200 characters of a decoding term: 4 records, none a prior intracranial decoder; all 7 "sulc" passages in the 16 population texts read as a recall sample, none a comparison. Read: [[2]](#ref-2), [[6]](#ref-6), [[9]](#ref-9), [[8]](#ref-8) (priors, source text); [[5]](#ref-5), [[10]](#ref-10) (priors, abstracts); [[3]](#ref-3) (nearest later result). Known-item recall 1.0 (3 of 3 cited depth-electrode decoders in the collection).
- M12 intracranial-overt-speech-acoustic-contamination-control. Inclusion rule: the same population; design compared: a contamination test or removal, an auditory-channel screen, or a decoded condition without vocal output. Counts: slot-filled 6,960; pattern match 618 (unique studies). Designs (of 18, categories overlapping): contamination test 5; auditory-channel screen 1; condition without vocal output 4 (Meng 2021 by its title); either 7; neither 10; unclassified 1 (Thomas 2023). Read: [[7]](#ref-7), [[12]](#ref-12), [[13]](#ref-13), [[2]](#ref-2), [[9]](#ref-9) (priors). Known-item recall 1.0 (2 of 2 same-group controls the target cites).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Verwoert, M., Ottenhoff, M. C., Tousseyn, S., van Dijk, J. P., Kubben, P. L., Herff, C. “Moving beyond the motor cortex: A brain-wide evaluation of target locations for intracranial speech neuroprostheses.” *Cell Reports*, 2025, 44(9), 116241. doi:[10.1016/j.celrep.2025.116241](https://doi.org/10.1016/j.celrep.2025.116241). Target. First public as bioRxiv preprint doi:10.1101/2024.11.29.626019 (v1, 2024-12-03). [wiki: doi-10.1016-j.celrep.2025.116241](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.celrep.2025.116241/article.md)
2. <a id="ref-2"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The nested hierarchy of overt, mouthed, and imagined speech activity evident in intracranial recordings.” *NeuroImage*, 2023, 269, 119913. doi:[10.1016/j.neuroimage.2023.119913](https://doi.org/10.1016/j.neuroimage.2023.119913). Prior; sEEG speech activity detection, 7 participants; bioRxiv 10.1101/2022.08.04.502829. [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
3. <a id="ref-3"></a>Feng, C., Zhang, E., Jia, Y., Zhu, Z., Zhu, J., Wu, D., et al. “Distributed cortico-subcortical networks enable robust speech state detection from sparse intracranial recordings.” *Frontiers in Neuroscience*, 2026, 20, 1816455. doi:[10.3389/fnins.2026.1816455](https://doi.org/10.3389/fnins.2026.1816455). Later; speech-state detection from sEEG, four participants. [later] [wiki: pmc-13194996-seeg-ssd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13194996-seeg-ssd/article.md) [wiki: pmc-13194996-sparseintr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13194996-sparseintr/article.md) [wiki: doi-10.3389-fnins.2026.1816455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2026.1816455/article.md)
4. <a id="ref-4"></a>Chen, J., Chen, X., Wang, R., Le, C., Khalilian-Gourtani, A., Jensen, E., et al. “Subject-Agnostic Transformer-Based Neural Speech Decoding from Surface and Depth Electrode Signals.” *bioRxiv*, 2024. doi:[10.1101/2024.03.11.584533](https://doi.org/10.1101/2024.03.11.584533). Prior; 43 grid participants (39 with additional strip, depth or grid electrodes) and 9 sEEG-only; journal version J Neural Eng 2025, doi:10.1088/1741-2552/adab21. [wiki: doi-10.1101-2024.03.11.584533](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.03.11.584533/article.md) [wiki: pmc-10980022-satrans-decode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10980022-satrans-decode/article.md) [wiki: doi-10.1088-1741-2552-adab21](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-adab21/article.md) [wiki: pmc-11773629-swintw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11773629-swintw/article.md) [wiki: pmc-11773629-sdtrans](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11773629-sdtrans/article.md)
5. <a id="ref-5"></a>Soroush, P. Z., Herff, C., Ries, S., Shih, J. J., Schultz, T., Krusienski, D. J. “Contributions of Stereotactic EEG Electrodes in Grey and White Matter to Speech Activity Detection.” *2022 44th Annual International Conference of the IEEE Engineering in Medicine & Biology Society (EMBC)*, 2022, 4789-4792. doi:[10.1109/EMBC48229.2022.9871464](https://doi.org/10.1109/EMBC48229.2022.9871464). Prior; grey vs white matter sEEG contacts for speech activity detection.
6. <a id="ref-6"></a>Wu, H., Cai, C., Ming, W., Chen, W., Zhu, Z., Feng, C., et al. “Speech decoding using cortical and subcortical electrophysiological signals.” *Frontiers in Neuroscience*, 2024, 18, 1345308. doi:[10.3389/fnins.2024.1345308](https://doi.org/10.3389/fnins.2024.1345308). Prior; cortical vs subcortical sEEG; bioRxiv 10.1101/2023.11.12.566678. [wiki: doi-10.3389-fnins.2024.1345308](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2024.1345308/article.md) [wiki: pmc-10937352-cortsub](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10937352-cortsub/article.md) [wiki: doi-10.1101-2023.11.12.566678](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.11.12.566678/article.md)
7. <a id="ref-7"></a>Verwoert, M., Ottenhoff, M. C., Goulis, S., Colon, A. J., Wagner, L., Tousseyn, S., et al. “Dataset of Speech Production in intracranial Electroencephalography.” *Scientific Data*, 2022, 9(1), 434. doi:[10.1038/s41597-022-01542-9](https://doi.org/10.1038/s41597-022-01542-9). Prior; same group; participants P01-P10 of the target; bioRxiv 10.1101/2022.04.05.487183. [wiki: doi-10.1038-s41597-022-01542-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01542-9/article.md) [wiki: doi-10.1101-2022.04.05.487183](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.04.05.487183/article.md) [wiki: pmc-9307753-spproddata](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9307753-spproddata/article.md)
8. <a id="ref-8"></a>Feng, C., Cao, L., Wu, D., Zhang, E., Wang, T., Jiang, X., et al. “Acoustic inspired brain-to-sentence decoder for logosyllabic language.” *bioRxiv*, 2023. doi:[10.1101/2023.11.05.562313](https://doi.org/10.1101/2023.11.05.562313). Prior; Mandarin sentences from sEEG, four participants, cortical vs subcortical; journal version Cyborg and Bionic Systems 6:0257 (2025), doi:10.34133/cbsystems.0257. [wiki: doi-10.1101-2023.11.05.562313](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.11.05.562313/article.md) [wiki: pmc-12038182-seeg-mandarin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12038182-seeg-mandarin/article.md)
9. <a id="ref-9"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4(1), 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Prior; same group; one sEEG participant; bioRxiv 10.1101/2020.12.11.421149. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
10. <a id="ref-10"></a>Thomas, T. M., Singh, A., Bullock, L. P., Liang, D., Morse, C. W., Scherschligt, X., et al. “Decoding articulatory and phonetic components of naturalistic continuous speech from the distributed language network.” *Journal of Neural Engineering*, 2023, 20(4), 046030. doi:[10.1088/1741-2552/ace9fb](https://doi.org/10.1088/1741-2552/ace9fb). Prior; sEEG, eight participants; cited by the target.
11. <a id="ref-11"></a>Proix, T., Delgado Saa, J., Christen, A., Martin, S., Pasley, B. N., Knight, R. T., et al. “Imagined speech can be decoded from low- and cross-frequency intracranial EEG features.” *Nature Communications*, 2022, 13(1), 48. doi:[10.1038/s41467-021-27725-3](https://doi.org/10.1038/s41467-021-27725-3). Prior; grids with depth contacts, 13 participants; bioRxiv 10.1101/2021.01.26.428315. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features) [wiki: doi-10.1038-s41467-021-27725-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-021-27725-3/article.md) [wiki: doi-10.1101-2021.01.26.428315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.01.26.428315/article.md) [wiki: pmc-8748882-cfc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-cfc/article.md) [wiki: pmc-8748882-imaginedecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-imaginedecog/article.md) [wiki: pmc-8748882-lcf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-lcf/article.md)
12. <a id="ref-12"></a>Kohler, J., Ottenhoff, M. C., Goulis, S., Angrick, M., Colon, A. J., Wagner, L., et al. “Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework.” *Neurons, Behavior, Data analysis, and Theory*, 2022, 6(1). doi:[10.51628/001c.57524](https://doi.org/10.51628/001c.57524). arXiv:[2111.01457](https://arxiv.org/abs/2111.01457). Prior; same group; sEEG, three participants. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthesizing-speech-from-intracranial-depth-electrodes-using-an-encoder-decoder-framework) [wiki: arxiv-2111.01457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2111.01457/article.md)
13. <a id="ref-13"></a>Petrosyan, A., Voskoboinikov, A., Sukhinin, D., Makarova, A., Skalnaya, A., Arkhipova, N., et al. “Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes with a compact and interpretable neural network.” *Journal of Neural Engineering*, 2022, 19(6), 066016. doi:[10.1088/1741-2552/aca1e1](https://doi.org/10.1088/1741-2552/aca1e1). Prior; sEEG, two participants; bioRxiv 10.1101/2022.06.07.495084. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-decoding-from-a-small-set-of-spatially-segregated-minimally-invasive-intracranial-eeg-electro) [wiki: doi-10.1101-2022.06.07.495084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.06.07.495084/article.md)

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
- [`components/M05/intracranial-speech-recording-site.csv`](../../components/M05/intracranial-speech-recording-site.csv): M05 topic "intracranial-speech-recording-site", every candidate paper with its decision (7329 slot-filled, 618 pattern match, usual design in 16, 9 read in full)
- [`components/M12/intracranial-overt-speech-acoustic-contamination-control.csv`](../../components/M12/intracranial-overt-speech-acoustic-contamination-control.csv): M12 topic "intracranial-overt-speech-acoustic-contamination-control", every candidate paper with its decision (6960 slot-filled, 618 pattern match, usual design in 20, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

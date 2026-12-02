# High-resolution neural recordings improve the accuracy of speech decoding

Duraivel, Rahimpour, Chiang, Trumpis, Wang, Barth, Harward, Lad, Friedman, Southwell, Sinha, Viventi, Cogan. Nature Communications 14:6938, 2023 (bioRxiv 2022). [doi:10.1038/s41467-023-42555-1](https://doi.org/10.1038/s41467-023-42555-1) [doi:10.1101/2022.05.19.492723](https://doi.org/10.1101/2022.05.19.492723)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Same trials as test | No separate action |  | ● Standard (Usual practice.) |
| M02 Teacher signal | None; hand-marked labels | None |  | ● Standard (Usual practice.) |
| M03 Train / calibrate | Per-subject | Per-subject |  | ● Standard (Usual practice.) |
| M04 Use-time act | Overt non-word repetition, intraoperative | Overt speech |  | ● Standard (Short intraoperative session; no attempted or silent condition.) |
| M05 Sensing | Micro-ECoG, 128/256 ch, 1.33–1.72 mm | Grids 3 mm or more, base 40 | 29 of 40 | ● Standard (Departs in scale; micro arrays and subsampling precede it.) |
| M06 Decoding | SVD-LDA; seq2seq RNN | LDA named, base 40 | 15 of 40 | ● Standard (Seq2seq follows Makin 2020; gain tested on one split.) |
| M07 Runtime aids | No LM, 9 phonemes | No LM, closed set |  | ● Standard (Usual practice.) |
| M08 Output | Phoneme label, offline | Class label |  | ● Standard (Usual practice.) |
| M09 Confirmation | None (offline) | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Hand-marked onsets | Hand labels |  | ● Standard (Usual practice.) |
| M12 Evaluation | 20-fold CV; cross-cohort | k-fold CV, base 40 | 22 of 40 | ● Standard (Cohort-confounded technology comparison; token not grouped.) |
| M13 Hardware & limits | Acute intraoperative | Offline clinical |  | ● Standard (Intraoperative, up to 15 min.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the sensor (M05): 128- or 256-channel micro-ECoG at 1.33–1.72 mm, where 29 of 40 earlier intracranial speech decoders used surface grids at 3 mm or more (pattern match, Appendix). It is standard, not ahead: micro-ECoG production decoding [[2]](#ref-2), [[3]](#ref-3), within-array subsampling in production [[4]](#ref-4) and a subsampled 2-mm array for heard syllables [[5]](#ref-5) precede it; Milsap, Makin and Muller report the same direction of effect. The gain over standard recordings compares separate cohorts with different amplifiers, settings and partly different tokens (Methods), so it does not isolate electrode scale; the resolution claim rests on subsampling in two of four subjects (Results).

## Against the field, component by component

### M05 Sensors: micro-ECoG pitch and coverage

**Usual approach:** surface grids at 3 mm or more in 29 of 40 prior decoders, a micro array in any participant in 3 of 40 (pattern match, Appendix).

**State of the art:** Spalding et al. (2026) [later], same group and arrays in eight patients: 9-way phoneme accuracy 0.31 with cross-patient alignment and 0.24 patient-specific (chance 0.11), rising as simulated pitch falls from 10 to 1.5 mm [[6]](#ref-6); both are below the target's 36.6%.

Kellis et al. decoded words from 1-mm grids in one patient [[2]](#ref-2). Milsap et al. put 32 micro-ECoG contacts at 1 mm over vSMC in one participant, found standard density worse across subjects, and called full vSMC coverage at 1 mm ideal [[3]](#ref-3). Makin et al. dropped every other channel of 4-mm grids and error rates rose about four times [[4]](#ref-4). Muller et al. subsampled a 2-mm array to 4 and 8 mm and accuracy rose with density in three patients, for heard syllables [[5]](#ref-5); neither it nor Milsap et al. is cited, though the target cites the same group's 2016 spatial-resolution analysis (ref. 27). The same group had recorded human micro-ECoG intraoperatively for speech [[7]](#ref-7) and during heard words [[8]](#ref-8), without a decoder. The addition is scale: 128–256 micro contacts in every subject, where three priors had micro arrays. Ahead fails because those priors share the design, and the density effect is shown within-array in two subjects: standard.

### M06 Decoding: SVD-LDA and seq2seq

**Usual approach:** LDA is named in 15 of 40 prior decoders, PCA or SVD in 20, an encoder-decoder in 4, including Makin et al. [[4]](#ref-4), cited for the target's seq2seq (mentions).

**State of the art:** Spalding et al. (2026) [later], as in M05 [[6]](#ref-6). With the same arrays, nine classes and 20-fold cross-validation, the later patient-specific PCA-SVM scores 0.24, below the target's 36.6% (chance 11.11%, Fig. 4b); decoders differ and patient overlap is not stated (inference).

The seq2seq gain (S1 46.4% versus 34.4%) compares one 80/20 split with 5-fold LDA in two subjects (Methods); a later patient-specific CTC-RNN (PER, seven patients) did not beat chance, which its authors attribute to limited data [[6]](#ref-6). Verdict: standard.

### M12 Evaluation: cross-cohort comparison

**Usual approach:** k-fold cross-validation over trials, named in 22 of 40 prior decoders; held-out blocks or sessions in 2, held-out subjects in 0, a random seed in 0 (pattern match, Appendix). The target uses stratified 20-fold over trials (code) and compares cohorts.

**State of the art:** unseen-participant evaluation by 5-fold cross-validation over participants, spectrogram PCC 0.765 for speech synthesis, Chen et al. (2024) [later] [[9]](#ref-9); a protocol yardstick with no number comparable to phoneme accuracy. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Same trials as test | No separate action | – | standard |
| M02 Training-only supervision | None; hand-marked labels | None | – | standard |
| M03 Training and adaptation | Per-subject | Per-subject | – | standard |
| M04 Use-time action | Overt non-word repetition, intraoperative | Overt speech | – | standard |
| M05 Sensors | Micro-ECoG, 128/256 ch, 1.33–1.72 mm | Grids 3 mm or more, base 40 (pattern match 29) | [[6]](#ref-6) (2026): 9-way 0.24 single-patient, 0.31 aligned (chance 0.11) | standard |
| M06 Processing and decoding | SVD-LDA; seq2seq RNN | LDA named, base 40 (pattern match 15) | [[6]](#ref-6) (2026): 9-way 0.24 single-patient, 0.31 aligned (chance 0.11) | standard |
| M07 Lexicon and LM | No LM, 9 phonemes | No LM, closed set | – | standard |
| M08 Output | Phoneme label, offline | Class label | – | standard |
| M09 Confirmation | None (offline) | Offline | – | not applicable |
| M10 Correction | None (offline) | Offline | – | not applicable |
| M11 Reference construction | Hand-marked onsets | Hand labels | – | standard |
| M12 Evaluation | 20-fold CV; cross-cohort | k-fold CV, base 40 (pattern match 22) | [[9]](#ref-9) (2024): 5-fold over subjects, PCC 0.765 (synthesis) | standard |
| M13 Device and cost | Acute intraoperative | Offline clinical | – | standard |

## Where the claims outrun the evidence

- Cohort confound (M05, M12). The 4-way vowel result (71% against 36.7% ECoG, 36.5% SEEG, Fig. 4c) compares four intraoperative patients (mean age 53, DBS or tumour; Intan) with eleven epilepsy patients (mean age 28.5 in Results, 30 in Methods; Natus), some of whom "repeated different speech tokens" (Methods); Fig. 2c pools 60 standard electrodes over eleven patients against 63–149 per micro-ECoG subject. The authors equate phonemes and trials (Methods) and state: "Our work is limited by not providing a direct comparison of decoding performance against high-density ECoG (4-mm inter-electrode spacing)" (Discussion), answered with subsampling.
- Inconsistencies. Abstract 35%, Results 36%. S1 phoneme error: 0.91 versus 1.4 bits (Results), 0.99 versus 1.68 (Fig. 6c).
- Subsampling (M05). "Accurate decoding was dependent on the high-spatial resolution" (Abstract) rests on S1 and S2: medians of 20–35% at 10–4 mm against 55–60% for the full array (Fig. 5a), restricted, as the authors state, to S1 and S2 for SNR and data (Results).
- "Best phoneme decoding scores for surface neural recordings" (M06, Results). Ramsey et al. reached 71.9% on four isolated phonemes (mean of five patients, empirical chance 29.4%) with 3–4 mm grids [[10]](#ref-10), level with the target's 71% on four vowels (inference).
- Token leakage (M12). In S1–S3 each non-word appears three times (Results, Fig. 1) and folds are stratified by phoneme label only (code), so repetitions of one token can sit in training and test (inference).

## What the field needs next

- M05: record micro-ECoG and a 4-mm or 10-mm grid in the same patient and session, and subsample in every subject.
- M12: group folds by token or block and fix seeds.
- M06: compare seq2seq and linear decoders on identical partitions with repeated seeds.

## Questions for the authors

- How many trials per vowel entered the 4-way comparison per cohort?
- How were the 35% and 36% figures computed, and which S1 phoneme errors (Results or Fig. 6c) are correct?

## Appendix: literature search

- **Setting (all topics).** Every candidate of the published ledger pattern (intracranial signal and speech unit in the ledger text; 904 folders, 618 unique studies) has a decision. Population: decoders of produced, attempted, mimed or imagined speech content first public before 2021-11 (target first public 2022-05, bioRxiv), versions merged by title: 40 unique studies, including Makin 2020 added from the target's reference list. Excluded: reviews, perception decoders, mapping without a speech-content decoder, non-speech BCIs, scalp EEG. 2021-11 to 2022-11 is [concurrent] (11 studies). Design precedents outside the population count as priors: Muller 2016 [[5]](#ref-5) (perception), same-group device papers [[7]](#ref-7), [[8]](#ref-8).
- **M05 / intracranial-speech-electrode-scale** (published table, reused). Inclusion rule: setting above; design of interest: electrode scale (micro 2 mm or less, HD 3–5 mm, clinical about 1 cm, intracortical); secondary: within-array subsampling. Counts: slot-filled 7,329; pattern match 618 unique studies; population 40: HD only 14, clinical only 8, mixed 7 (2 with a 1-mm micro array in one participant), micro in all participants 1, intracortical or hybrid 7, sEEG 1, unclassified 2; within-array subsampling in production 1 of 40. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6). Known-item recall 1.0 over 10 target-cited prior decoders (9 of 10 by pattern alone). Target-cited prior outside the ledger: Jiang 2016 EMBC (target ref. 7), a speech decoder described through the target's citation.
- **M06 / intracranial-speech-classifier-family** (published table, reused). Inclusion rule: setting above; design of interest: decoder family (LDA on PCA/SVD features, template or nearest centroid, encoder-decoder network). Counts: pattern match 618 unique studies; population 40; mentions: LDA 15, PCA or SVD 20, encoder-decoder 4, LSTM/RNN/GRU 7; template or nearest centroid 2 (read). Read in full: [[4]](#ref-4), [[10]](#ref-10), [[6]](#ref-6). Known-item recall 1.0 (same 10 decoders).
- **M12 / intracranial-speech-test-partition** (published table, reused). Inclusion rule: setting above; design of interest: test partition and chance; secondary: same-patient versus cross-cohort technology comparison. Counts: pattern match 618 unique studies; population 40; mentions: k-fold 22, leave-one-out 8, held-out block or session 2, held-out subject 0, label permutation 15, random seed 0; cross-cohort density comparison 1 (Milsap 2019). Read in full: [[3]](#ref-3), [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Duraivel, S., Rahimpour, S., Chiang, C., Trumpis, M., Wang, C., Barth, K., et al. “High-resolution neural recordings improve the accuracy of speech decoding.” *Nature Communications*, 2023, 14, 6938. doi:[10.1038/s41467-023-42555-1](https://doi.org/10.1038/s41467-023-42555-1). Target. Published version (PMC10628285, 2023-11-06); first public as bioRxiv 10.1101/2022.05.19.492723 (2022-05-20). Code: Zenodo 10.5281/zenodo.8384194. [wiki: pmc-10628285-uecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10628285-uecog/article.md) [wiki: doi-10.1038-s41467-023-42555-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-023-42555-1/article.md)
2. <a id="ref-2"></a>Kellis, S., Miller, K., Thomson, K., Brown, R., House, P., Greger, B. “Decoding spoken words using local field potentials recorded from the cortical surface.” *Journal of Neural Engineering*, 2010, 7(5), 056007. doi:[10.1088/1741-2560/7/5/056007](https://doi.org/10.1088/1741-2560/7/5/056007). Prior; deciding prior for M05 (16-electrode 1-mm micro-ECoG grids, one patient, spoken words). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface) [wiki: doi-10.1088-1741-2560-7-5-056007](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-5-056007/article.md) [wiki: pmc-2970568-lfpwords](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2970568-lfpwords/article.md)
3. <a id="ref-3"></a>Milsap, G., Collard, M., Coogan, C., Rabbani, Q., Wang, Y., Crone, N. E. “Keyword Spotting Using Human Electrocorticographic Recordings.” *Frontiers in Neuroscience*, 2019, 13, 60. doi:[10.3389/fnins.2019.00060](https://doi.org/10.3389/fnins.2019.00060). Prior; deciding prior for M05 (1-mm micro-ECoG over vSMC in one participant, overt CV keywords, standard versus HD versus micro coverage). Not cited by the target. [wiki: pmc-6389788-ecogkws](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6389788-ecogkws/article.md) [wiki: doi-10.3389-fnins.2019.00060](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2019.00060/article.md)
4. <a id="ref-4"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). Prior; deciding prior for M05 (4-mm grid downsampled to 8 mm) and M06 (encoder-decoder RNN); cited by the target as ref. 21. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md) [wiki: pmc-10560395-makin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560395-makin/article.md)
5. <a id="ref-5"></a>Muller, L., Felix, S., Shah, K. G., Lee, K., Pannu, S., Chang, E. F. “Thin-film, high-density micro-electrocorticographic decoding of a human cortical gyrus.” *2016 38th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)*, 2016, 1528-1531. doi:[10.1109/EMBC.2016.7591001](https://doi.org/10.1109/EMBC.2016.7591001). Prior; deciding prior for M05 (128-electrode thin-film micro-ECoG at 2 mm over STG, heard syllables, subsampled to 4 and 8 mm). Not cited by the target. [wiki: pmc-5789448-uecog-gyrus](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5789448-uecog-gyrus/article.md) [wiki: pmc-5789448-uecoggyrus](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5789448-uecoggyrus/article.md)
6. <a id="ref-6"></a>Spalding, Z., Duraivel, S., Rahimpour, S., Wang, C., Barth, K., Schmitz, C., et al. “Shared latent representations of speech production for cross-patient speech decoding.” *Nature Communications*, 2026, 17, 8716. doi:[10.1038/s41467-026-75455-1](https://doi.org/10.1038/s41467-026-75455-1). Later (same group); state of the art for M05 and M06 (same arrays, eight patients, 9-way phonemes, pitch subsampling, cross-patient alignment). bioRxiv 10.1101/2025.08.21.671516. [later] [wiki: pmc-13490415-sharedlat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13490415-sharedlat/article.md) [wiki: doi-10.1038-s41467-026-75455-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-026-75455-1/article.md) [wiki: doi-10.1101-2025.08.21.671516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.08.21.671516/article.md) [wiki: pmc-12393509-sharedlat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12393509-sharedlat/article.md) [wiki: pmc-12393509-crosspatient-cca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12393509-crosspatient-cca/article.md) [wiki: pmc-12393509-crosspat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12393509-crosspat/article.md) [wiki: pmc-13490415-xpat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13490415-xpat/article.md) [wiki: pmc-13490415-crosslatent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13490415-crosslatent/article.md) [wiki: pmc-13490415-crosspat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13490415-crosspat/article.md) [wiki: pmc-13490415-latent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13490415-latent/article.md)
7. <a id="ref-7"></a>Chiang, C., Wang, C., Barth, K., Rahimpour, S., Trumpis, M., Duraivel, S., et al. “Flexible, high-resolution thin-film electrodes for human and animal neural research.” *Journal of Neural Engineering*, 2021, 18(4), 045009. doi:[10.1088/1741-2552/ac02dc](https://doi.org/10.1088/1741-2552/ac02dc). Prior (same group); LCP thin-film arrays with human intraoperative recordings; no speech decoder. [wiki: pmc-8496685-thinfilm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8496685-thinfilm/article.md)
8. <a id="ref-8"></a>Trumpis, M., Chiang, C., Orsborn, A. L., Bent, B., Li, J., Rogers, J. A., et al. “Sufficient sampling for kriging prediction of cortical potential in rat, monkey, and human µECoG.” *Journal of Neural Engineering*, 2021, 18(3), 036011. doi:[10.1088/1741-2552/abd460](https://doi.org/10.1088/1741-2552/abd460). Prior (same group); spatial sampling of human micro-ECoG during speech stimuli; no decoder. [wiki: pmc-8058280-krigingecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8058280-krigingecog/article.md)
9. <a id="ref-9"></a>Chen, J., Chen, X., Wang, R., Le, C., Khalilian-Gourtani, A., Jensen, E., et al. “Subject-Agnostic Transformer-Based Neural Speech Decoding from Surface and Depth Electrode Signals.” *bioRxiv*, 2024. doi:[10.1101/2024.03.11.584533](https://doi.org/10.1101/2024.03.11.584533). Later; state of the art for M12 (leave-one-subject-out speech synthesis, spectrogram PCC). [later] [wiki: doi-10.1101-2024.03.11.584533](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.03.11.584533/article.md)
10. <a id="ref-10"></a>Ramsey, N. F., Salari, E., Aarnoutse, E. J., Vansteensel, M. J., Bleichner, M. G., Freudenburg, Z. V. “Decoding spoken phonemes from sensorimotor cortex with High-Density ECoG grids.” *NeuroImage*, 2018, 180(Pt A), 301-311. doi:[10.1016/j.neuroimage.2017.10.011](https://doi.org/10.1016/j.neuroimage.2017.10.011). Prior; HD-ECoG (3-4 mm) four-phoneme classification, compared under M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-phonemes-from-sensorimotor-cortex-with-high-density-ecog-grids) [wiki: doi-10.1016-j.neuroimage.2017.10.011](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.neuroimage.2017.10.011/article.md) [wiki: pmc-6433278-hdecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6433278-hdecog/article.md)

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
- [`components/M05/intracranial-speech-electrode-scale.csv`](../../components/M05/intracranial-speech-electrode-scale.csv): M05 topic "intracranial-speech-electrode-scale", every candidate paper with its decision (7329 slot-filled, 618 pattern match, usual design in 2, 4 read in full)
- [`components/M06/intracranial-speech-classifier-family.csv`](../../components/M06/intracranial-speech-classifier-family.csv): M06 topic "intracranial-speech-classifier-family", every candidate paper with its decision (7345 slot-filled, 618 pattern match, usual design in 14, 4 read in full)
- [`components/M12/intracranial-speech-test-partition.csv`](../../components/M12/intracranial-speech-test-partition.csv): M12 topic "intracranial-speech-test-partition", every candidate paper with its decision (6960 slot-filled, 618 pattern match, usual design in 132, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A high-performance neuroprosthesis for speech decoding and avatar control](../a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/) (2023). Text, voice and avatar from ECoG in one participant hold as a demonstration; sensor and decoder are standard, and an LM trained on the test pool inflates the text result.
- [A high-performance speech neuroprosthesis](../a-high-performance-speech-neuroprosthesis/) (2023). Large-vocabulary attempted-speech decoding in one participant holds; sensor, decoder and LM were already in the field, and the resolution attribution and cross-study ratios outrun the evidence.
- [Decoding and synthesizing tonal language speech from brain activity](../decoding-and-synthesizing-tonal-language-speech-from-brain-activity/) (2023). Separate tone and syllable streams (M06) are standard: tone sub-networks and recognize-then-synthesize exist in earlier interfaces. Synthesis evaluation (M12) is behind: no decoder-level null.
- [Decoding speech perception from non-invasive brain recordings](../decoding-speech-perception-from-non-invasive-brain-recordings/) (2023). Contrastive M/EEG decoding (M06) and subject-layer pooling (M03) were ahead in 2022 and are now standard; tests reuse training participants, and EEG headline and EEG zero-shot claims outrun the data.
- [Direct speech reconstruction from sensorimotor brain activity with optimized deep learning models](../direct-speech-reconstruction-from-sensorimotor-brain-activity-with-optimized-deep-learning/) (2023). Per-subject pipeline/architecture search (M06) is standard: prior in video-to-speech, gain only vs a random draw. M12 nulls are standard; released code scores 92-100% word ID on target spectrograms.
- [Semantic reconstruction of continuous language from non-invasive brain recordings](../semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings/) (2023). LM candidates scored by encoding-model likelihood (M06) were ahead in 2022, as the authors claim; the scorer is now overtaken. GPT prior (M07) is standard; one pilot-touched test story limits M12.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

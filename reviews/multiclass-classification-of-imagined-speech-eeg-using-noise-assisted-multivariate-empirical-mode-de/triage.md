# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | Dash et al. 2022 (IEEE Sensors Letters 6(2), doi 10.1109/LSENS.2022.3142349) is confirmed: its abstract decomposes multichannel EEG for imagined commands by multivariate fast and adaptive EMD. Kamble et al. 2021 (doi 10.1201/9781003147817-5) exists, but its abstract was not available here, so it is added as unclassified. Biswas and Sinha 2018 could not be located. Counts are now 4 of 70 EMD family, 2 multivariate; population 78, 8 unclassified. | Verdict; M06 Decomposition usual approach; Appendix; both audits; extra.json; slots.json |
| 2 | accept | The full quote ends "for imagined speech EEG signals"; no prior decoder uses the noise-assisted variant; multivariate EMD (APIT-MEMD, MFAEMD) precedes it. | M06 Decomposition paragraph |
| 3 | accept | 15.59 is a fold standard deviation (Table 2); the four-branch maximum is 6.27 (S5). | M06 Classifier paragraph; notes t42 |
| 4 | accept | IMF frequency ranges are not reported; the low-band split is now conditional on dyadic filter-bank behaviour. | M06 Decomposition paragraph |
| 5 | accept | Sec. 3.3 and Fig. 6 show participant 7 only. | Verdict; claims-outrun bullet; notes t41 |
| 6 | accept in part | Nitta et al. 2023 (published 2023-05-18) reports a CNN on five imagined vowels, 72.6% over 5 subjects (Abstract). It is now recorded as a [concurrent] decoder. Its protocol was not checked beyond the abstract, so it is not named as leave-one-subject-out. It is added to the Appendix, not the Verdict, to keep the body within length. | Appendix; audit screen; refs |
| 7 | accept in part | Ko et al. 2021 was screened: the arXiv abstract evaluates multi-scale CNNs on active and passive BCI paradigms with no imagined-speech evaluation, and the published version was not available. It is recorded as excluded; the multi-scale count is unchanged (1 of 70). | Appendix; audit outside_population |
| 8 | accept | M06 slot now has n 70, matched 66, and the field "No EMD decomposition, of 70 prior". | slots.json; table |
| 9 | accept | The target cites Li et al. 2021, not Lee et al. 2023. | M06 Classifier paragraph |
| 10 | accept in part | This review's own recall is now reported: 0 of 1 (Li et al. 2021 is not in the collection). The table's stored 0.33 is kept only with a label saying it belongs to an earlier target, because the gate reads the stored value. | Appendix; audit known_item_recall |
| 11 | accept | Sec. 3.1, Sec. 2.2 and the Abstract support the row fields. | row.json en (speaker, session, task, vocabulary, key_result) |
| 12 | accept | The leakage reading is now conditional on windows rather than trials being split. | M06 Decomposition, state of the art |

Totals: 8 accepted, 4 accepted in part, 0 rejected. The standing is unchanged: no shared measure.

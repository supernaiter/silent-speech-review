# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Journal abstract (OpenAlex, JNE 22(6):066014) reads "first study on multi-modality assisted decoding for non-invasive Chinese speech BCIs"; arXiv v1 Abstract/Sec. 6 has the broader claim | Verdict, M02 section, header (v1 reviewed), verdict.json, linkedin.txt; notes t43 |
| 2 | accept | Li et al. 2023 NER, doi:10.1109/NER52421.2023.10123748 (registry checked; cited as [16] in EEGAlign) classifies spoken Mandarin monosyllables from EEG | M04 population 11, scalp EEG overt 1; Verdict, M04 section, Appendix, slots, audit, linkedin |
| 3 | accept | EEGAlign abstract: 82.37% top-1 of 101 candidates, reading-aloud EEG, text + wav2vec 2.0 contrastive alignment, complementary axes | Verdict, standing.today, M02 state of the art, M02 audit state_of_the_art, references |
| 4 | accept | src/train.py widths: Mel 12, fastText 30, wav2vec2 102, HuBERT 76, BERT 76; Table 2 fastText+Mel 32.83 vs BERT+wav2vec2 33.81 top-5 | Verdict and M02 reworded (42 to 178 maps; width alone not the cause); "Fig. 6 fits" removed |
| 5 | accept in part | Dash 2020 Methods: jaw air-bladder sensor recorded; Discussion rebuts with earlier comparison. Published table classification kept (no contamination test in that paper), with the reason and the six-of-12 same-group share stated | M12 section, Appendix, M12 audit slug-keyed note |
| 6 | accept | Inoue 2026: EMG-only 26.9%, cEEGrid-only 28.1%, orthogonalized 24.5% | M12 state of the art |
| 7 | accept | Sec. 3.1: "12-60 years old" | M13 slot, row en.speaker |
| 8 | accept in part | Wang et al. 2024 ICASSPW (registry checked) combines speech SSL and text embeddings as EEG inputs; named as an outside prior and the pattern limits stated; the bounded sentence was dropped for length | M02 usual approach, Appendix, M02 audit outside_priors |
| 9 | accept | SACM title page lists Wang, Jia, Shen, ..., Shu, Hu, Wu | M02 section, Appendix |
| 10 | accept | Sec. 6: "silent reading paradigms and more complex sentence decoding tasks" | What the field needs next |
| 11 | accept | Chance 16.7% and 20%; Dash SST-CNN 96.65 ± 2.88% in production | M04 state of the art, Verdict ("up to") |
| 12 | accept | OpenAlex: article 066014 | header, reference 1, .bib |
| 13 | accept | Folder doi-10.3389-fnhum.2020.00290 carries a wrong DOI | dropped from Dash pid list |
| 14 | accept | Figure-use sentence is a process note | extra.json verification_status reduced to code provenance and version |
| 15 | accept | Language-only first; design from Dash 2020 | M04 section sentence, slots note |

Counts: 13 accepted, 2 accepted in part, 0 rejected.

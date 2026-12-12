# Triage: voicing-classification-of-visual-speech-using-convolutional-neural-networks

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Almajai and Milner 2008 Table 1, row NA, v+Δv+ΔΔv, 16 clusters: 96.7 (static 95.2); 97% is the rounded Sec. 4.3 prose. | Verdict (96.7%, margin 0.96, calc), claims bullet 1 (gap 2.4; static 95.2 vs 92.61), verdict.json short/standing; notes a5 |
| 2 | applied | Rules: a component shown once is standard; Noda et al. 2014 (Interspeech, DOI 10.21437/Interspeech.2014-293) trained a CNN on mouth images, read at the Abstract. Count 0 of 31 for convolutional speech activity/voicing detectors still holds. | M06 verdict standard in Verdict, section, slots, extra.json; Noda cited and added to notes and audit reads |
| 3 | applied in effect | DOI 10.21437/Interspeech.2015-327 resolves to an emotion-clustering paper; correct is 10.21437/Interspeech.2015-519, pp. 2400-2404. McLoughlin and Song is dropped from the body (finding 4), so the reference is removed rather than corrected. | refs.json, bib, refs, row |
| 4 | applied | Ribeiro 2019, Shandiz and Tóth 2021, McLoughlin and Song 2015 are non-video and outside the inclusion rule; removed from body and references; McLoughlin moved from concurrent to excluded in the audit. Marcheret et al. 2015 Sec. 3.1: DNN visual-only speech activity detectors on DCT or scattering features. | M06 section (Marcheret [concurrent]), Appendix concurrent list, audit decisions |
| 5 | applied in part | Petsatodis et al. 2009 and Dov et al. 2015 are cited by Marcheret et al. (refs. [4], [5]) and are outside the collection; only titles are available, so Petsatodis is counted with feature type not described and Dov et al. as a learned non-convolutional (diffusion-map) representation, counted as prior at the window edge (April 2015 issue). | Population 31; denominators in Verdict-adjacent text, table, Appendix, audit |
| 6 | applied | Sharma et al. use 27 training speakers, filtered utterances and another split. | M06 State of the art cell set to "–"; prose states the later result is unmatched and that 96.5% on seen speakers does not exceed 97.66%; standing.today rewritten |
| 7 | applied | Sharma et al. Table 1 rows CNN2015 = 96.7/72 (Almajai and Milner values), DCT2008 = 97.66/74.68 (target values). | Claims bullet 4; notes s4 |
| 8 | applied | Process wording. | Appendix: "also read"; earlier-run recall clause removed |
| 9 | applied | Three-class output unprecedented in the population (0 of 31). | M08 note |

# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Wu et al. 2022 Sec. 4.1: 12-dimensional features (six points), CREPE F0 from audio, split of 1,129 training and 60 test utterances; the target has 4 points, no F0, a 1,226/63/65 split, and no WER | M06 table cell set to "–"; the M06 state-of-the-art line now names the differences; the audit metric text is updated |
| 2 | accept | Vojtech et al. 2021 published 2021-05-12 (DOI record); four laryngectomy participants, synthetic speech rated more intelligible than EL speech | First Verdict sentence now reads "Against prior work"; concurrent study added to that sentence; `short` and `standing.basis` updated; notes c4 |
| 3 | accept | doi.org returns 404 for 10.1016/j.csl.2015.09.008; the DOI record of 10.1016/j.csl.2015.03.005 gives CSL 36, 274-293, issued 2016-03 | refs.json hueber2016statistical: DOI and year fixed; .md and .bib rebuilt |
| 4 | accept | Rameau 2020, Head & Neck 42(5):839-845, doi:10.1002/hed.26057, epub 2019-12-26; Kaushal 2026 cites it as sEMG binary utterance classification in laryngectomy | M12 population is now 53, with 3 patient-tested recognizers (no source text in the collection); Verdict, M12 section, Appendix, slots, M12 audit slug keys; new reference rameau2020pilot |
| 5 | accept | Gonzalez-Lopez et al. 2020 Sec. 4.1: a patient was recorded, but no result is reported for her | M12 opening now says "reported no result from a laryngectomy participant"; the Appendix says "without a laryngectomy participant result" |
| 6 | accept | Wang et al. 2014 used text-level recognition with a generic TTS voice | M06 verdict paragraph now says frame-synchronous decoupling is new and that text-level decoupling already existed [Wang 2014] |
| 7 | accept | Target refs [21], [22], [25] and [30] are direct-mapping studies without source text in the collection | M06 count is now 44 of 51; studies from 2017 to 2020 are now 23; Appendix names the four; slots and audit note updated |
| 8 | accept | Sec. 2.1 says only that EMA was recorded simultaneously with the audio; Sec. 3.5 compares outputs with the original alaryngeal speech | The claims bullet and the M04 cell are reworded |
| 9 | accept in part | Liu et al. 2016 Table 1: MCD 3.09 dB, MNGU0, 6 sensors, 1,000 training utterances | One sentence added in the M06 state-of-the-art paragraph, stated as not matched in sensors, split or MCD convention |
| 10 | accept | writer_lessons bans "reused" and "published table" in JSON | extra.json key renamed to topic_table_extended |

Gates after triage: check_review 0 FAIL with 1 WARN (read budget only); verify_quotes 57 found, 0 missing; audit_tally passes for both audits. Body is 6,787 characters. claims.md has been rebuilt and re-mapped, and compact.md regenerated.
